
import os
import django
from django.utils import timezone
from datetime import date
from django.db.models import Q

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from church.models import Member, CulteSession, Attendance, CulteAttendance, CulteType

def diagnostic_report_data():
    print("--- Diagnostic des données du Rapport (Mai 2026) ---")
    
    # 1. Membres
    total = Member.objects.count()
    hommes = Member.objects.filter(genre='H').count()
    femmes = Member.objects.filter(genre='F').count()
    enfants = Member.objects.filter(genre='E').count()
    actifs = Member.objects.filter(status='REGULAR').count()
    visiteurs = Member.objects.filter(status='VISITOR').count()
    
    print(f"Membres Totaux: {total}")
    print(f"  - Hommes: {hommes}")
    print(f"  - Femmes: {femmes}")
    print(f"  - Enfants: {enfants}")
    print(f"  - Actifs (Y): {actifs}")
    print(f"  - Visiteurs: {visiteurs}")

    # 2. Sessions Mai 2026
    start = date(2026, 5, 1)
    end = date(2026, 5, 31)
    sessions = CulteSession.objects.filter(date__date__gte=start, date__date__lte=end)
    print(f"\nSessions en Mai 2026: {sessions.count()}")
    
    for s in sessions:
        stats = s.get_attendance_stats()
        print(f"  - {s.theme} | Type: {s.culte_type.name} | Total: {stats['total']}")
        # Vérif si le type est reconnu comme N, M ou T
        name = s.culte_type.name.lower()
        is_n = 'matinal' in name or 'prière' in name
        is_m = 'vesp' in name or 'réveil' in name
        is_t = 'domin' in name
        print(f"    Classification: N={is_n}, M={is_m}, T={is_t}")

    # 3. Calcul du taux
    total_presences = sum(s.get_attendance_stats()['total'] for s in sessions)
    nb_cultes = sessions.count()
    if actifs > 0 and nb_cultes > 0:
        taux = (total_presences / (actifs * nb_cultes)) * 100
        print(f"\nCalcul Taux: ({total_presences} / ({actifs} * {nb_cultes})) * 100 = {taux}%")

if __name__ == "__main__":
    diagnostic_report_data()
