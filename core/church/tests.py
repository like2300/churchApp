from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Church, Location, Member, CulteSession, CulteType, Attendance, CulteAttendance, UserProfile
from datetime import timedelta

class ChurchAppTests(TestCase):
    def setUp(self):
        # 1. Créer une localisation et une église
        self.location = Location.objects.create(name="Brazzaville")
        self.church = Church.objects.create(name="Paroisse Test", location=self.location)
        
        # 2. Créer un utilisateur Admin
        self.user = User.objects.create_user(username='admin', password='password123')
        self.profile = UserProfile.objects.create(user=self.user, church=self.church, role='ADMIN_CHURCH')
        
        # 3. Créer des membres (1 régulier, 1 visiteur)
        self.member = Member.objects.create(
            first_name="Jean", last_name="Dupont", genre="H", 
            church=self.church, status="REGULAR"
        )
        self.visitor = Member.objects.create(
            first_name="Marie", last_name="Visite", genre="F", 
            church=self.church, status="VISITOR"
        )
        
        # 4. Créer un type de culte et une session
        self.culte_type = CulteType.objects.create(name="Culte Dominical")
        self.session = CulteSession.objects.create(
            church=self.church, culte_type=self.culte_type, 
            theme="Test Theme", date=timezone.now()
        )
        
        # Client de test
        self.client = Client()
        self.client.login(username='admin', password='password123')

    def test_home_page_loads(self):
        """Vérifie que la page d'accueil s'affiche et calcule les stats"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('total_members', response.context)
        self.assertEqual(response.context['total_members'], 2)

    def test_individual_attendance(self):
        """Teste l'enregistrement d'une présence individuelle"""
        response = self.client.post(reverse('attendance_create'), {
            'mode': 'individuel',
            'member': self.member.id,
            'culte_session': self.session.id
        })
        # Redirige vers member_detail après succès
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Attendance.objects.filter(member=self.member, culte_session=self.session).exists())

    def test_global_attendance_with_visitor(self):
        """Teste l'enregistrement global avec promotion de visiteur"""
        response = self.client.post(reverse('attendance_create') + '?mode=global', {
            'mode': 'global',
            'culte_session': self.session.id,
            'hommes': 10,
            'femmes': 15,
            'enfants': 5,
            'visitors': [self.visitor.id] # Plusieurs visiteurs possibles maintenant
        })
        self.assertEqual(response.status_code, 302)
        
        # Vérifier CulteAttendance
        ca = CulteAttendance.objects.get(culte_session=self.session)
        self.assertEqual(ca.hommes, 10)
        self.assertEqual(ca.total, 30)
        
        # Vérifier que le visiteur a eu son pointage individuel
        self.assertTrue(Attendance.objects.filter(member=self.visitor, culte_session=self.session).exists())

    def test_mdevisp_report_stats(self):
        """Vérifie que le rapport MDEVISP utilise les calculs unifiés (entiers)"""
        # Créer une présence globale
        CulteAttendance.objects.create(
            culte_session=self.session, hommes=10, femmes=10, enfants=10, recorded_by=self.user
        )
        
        response = self.client.get(reverse('mdevisp_report'))
        self.assertEqual(response.status_code, 200)
        
        # Les stats de genre doivent être 10, 10, 10 (via global)
        self.assertEqual(response.context['hommes'], 10)
        self.assertEqual(response.context['femmes'], 10)
        self.assertEqual(response.context['enfants'], 10)
        
        # Le pourcentage doit être un entier
        self.assertIsInstance(response.context['pourcentage_mensuel'], int)

    def test_visitor_exclusion_after_marking(self):
        """Vérifie qu'un visiteur déjà marqué n'apparaît plus dans la liste globale"""
        # Marquer le visiteur comme présent
        Attendance.objects.create(member=self.visitor, culte_session=self.session)
        
        # Charger le formulaire global pour cette session
        response = self.client.get(reverse('attendance_create'), {
            'mode': 'global',
            'culte': self.session.id
        })
        
        # Le visiteur ne doit plus être dans la liste des visitors du contexte
        visitor_ids = [v.id for v in response.context['visitors']]
        self.assertNotIn(self.visitor.id, visitor_ids)
