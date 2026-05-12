
import os
import django
from django.utils import timezone
from datetime import timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from church.models import Church, Location, Member, CulteSession, CulteType, Attendance, CulteAttendance, UserProfile, GrowthConfig

def verify_visitor_attendance():
    print("--- Début de la vérification de la présence des visiteurs ---")
    
    # 1. Setup - S'assurer d'avoir une église, un type de culte et un utilisateur
    location, _ = Location.objects.get_or_create(name="Test Location")
    church, _ = Church.objects.get_or_create(name="Test Church", location=location)
    culte_type, _ = CulteType.objects.get_or_create(name="Culte Dominical")
    
    user, created = User.objects.get_or_create(username="testuser")
    if created:
        user.set_password("password123")
        user.save()
    
    profile, _ = UserProfile.objects.get_or_create(user=user, defaults={'church': church, 'role': 'AGENT'})
    
    # S'assurer que la config de croissance est là
    config = GrowthConfig.get_config()
    config.required_attendances = 2 # On met 2 pour tester la promotion facilement
    config.save()

    # 2. Créer une session de culte
    session = CulteSession.objects.create(
        church=church,
        culte_type=culte_type,
        theme="Vérification Visiteurs",
        date=timezone.now()
    )
    print(f"Session créée: {session}")

    # 3. Créer des visiteurs
    visitor1 = Member.objects.create(
        first_name="Jean", last_name="Visiteur1", genre="H", church=church, status="VISITOR"
    )
    visitor2 = Member.objects.create(
        first_name="Marie", last_name="Visiteur2", genre="F", church=church, status="VISITOR"
    )
    print(f"Visiteurs créés: {visitor1}, {visitor2}")

    # 4. Simuler le traitement de la vue attendance_create (mode=global)
    # Données simulées du POST
    hommes = 10
    femmes = 15
    enfants = 5
    visitor_ids = [str(visitor1.id), str(visitor2.id)]

    print(f"Simulation enregistrement global: H={hommes}, F={femmes}, E={enfants}, Visiteurs checked={visitor_ids}")

    # Logique de la vue :
    # a) CulteAttendance (Global)
    CulteAttendance.objects.update_or_create(
        culte_session=session,
        defaults={
            'hommes': hommes,
            'femmes': femmes,
            'enfants': enfants,
            'recorded_by': user
        }
    )

    # b) Attendance (Individuel pour les visiteurs cochés)
    for v_id in visitor_ids:
        member = Member.objects.filter(pk=v_id, church=church).first()
        if member:
            Attendance.objects.get_or_create(member=member, culte_session=session)
            print(f"Présence individuelle créée pour: {member}")

    # 5. Vérifications
    # Vérif global
    global_att = CulteAttendance.objects.get(culte_session=session)
    assert global_att.hommes == hommes
    assert global_att.femmes == femmes
    assert global_att.enfants == enfants
    print("✅ Vérification CulteAttendance réussie.")

    # Vérif individuels
    att1 = Attendance.objects.filter(member=visitor1, culte_session=session).exists()
    att2 = Attendance.objects.filter(member=visitor2, culte_session=session).exists()
    assert att1 is True
    assert att2 is True
    print("✅ Vérification Attendance individuels réussie.")

    # Vérif promotion (facultatif ici car il faut plusieurs présences)
    # Créons une autre présence pour visitor1 pour voir s'il devient REGULAR
    session2 = CulteSession.objects.create(
        church=church, culte_type=culte_type, theme="Deuxième Culte", date=timezone.now() - timedelta(days=7)
    )
    Attendance.objects.create(member=visitor1, culte_session=session2)
    
    # Re-trigger update_growth_status (normalement fait dans save() de Attendance)
    visitor1.refresh_from_db()
    print(f"Statut de {visitor1} après 2 présences: {visitor1.status}")
    
    if visitor1.status == 'REGULAR':
        print("✅ Promotion automatique vérifiée.")
    else:
        print("❌ Promotion automatique échouée (vérifiez GrowthConfig ou date_joined).")

    print("--- Fin de la vérification ---")

if __name__ == "__main__":
    verify_visitor_attendance()
