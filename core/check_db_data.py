
import os
import django
from django.utils import timezone
from datetime import date, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from church.models import CulteSession, Attendance, CulteAttendance, Member

def check_may_2026_data():
    print("--- Vérification des données pour Mai 2026 ---")
    
    # Période
    start_date = date(2026, 5, 1)
    end_date = date(2026, 5, 31)
    
    # 1. Sessions de culte
    sessions = CulteSession.objects.filter(date__date__gte=start_date, date__date__lte=end_date)
    print(f"Nombre de sessions en Mai 2026: {sessions.count()}")
    for s in sessions:
        stats = s.get_attendance_stats()
        print(f"  - Session: {s.theme} ({s.date}) | Total: {stats['total']}")

    # 2. Présences individuelles
    attendances = Attendance.objects.filter(culte_session__date__date__gte=start_date, culte_session__date__date__lte=end_date)
    print(f"Nombre de présences individuelles en Mai 2026: {attendances.count()}")

    # 3. Membres actifs (Y dans la formule MDEVISP)
    active_members = Member.objects.filter(status='REGULAR').count()
    print(f"Nombre de membres actifs (REGULAR): {active_members}")

    # 4. Simulation du calcul MDEVISP
    total_presences = sum(s.get_attendance_stats()['total'] for s in sessions)
    total_cultes = sessions.count()
    
    print(f"\nRésumé pour le calcul:")
    print(f"X (Total cultes) = {total_cultes}")
    print(f"Y (Effectif total) = {active_members}")
    print(f"Total présences réelles = {total_presences}")
    
    if active_members > 0 and total_cultes > 0:
        # Formule dans le code: (presences_actuel / (effectif_total * total_cultes_actuel)) * 100
        pct = (total_presences / (active_members * total_cultes)) * 100
        print(f"Taux de participation calculé: {pct}%")
    else:
        print("Taux de participation: 0% (car effectif=0 ou cultes=0)")

if __name__ == "__main__":
    check_may_2026_data()
