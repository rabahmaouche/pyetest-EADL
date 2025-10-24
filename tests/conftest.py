import pytest
from server import app,loadClubs,loadCompetitions
import os
import webbrowser

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def pytest_sessionfinish(session, exitstatus):
    """
    Ouvre automatiquement le rapport HTML de couverture après les tests.
    """
    coverage_dir = "htmlcov/index.html"
    report_path = os.path.abspath(coverage_dir)
    pytest_report = session.config.option.htmlpath

    print("\n Vérification des rapports...")

    # Ouvre le rapport pytest-html si présent
    if pytest_report and os.path.exists(pytest_report):
        print(f" Rapport Pytest : {pytest_report}")
        webbrowser.open(f"file://{os.path.abspath(pytest_report)}", new=2)

    # Ouvre le rapport de couverture si présent
    if os.path.exists(report_path):
        print(f"Rapport de couverture : {report_path}")
        webbrowser.open(f"file://{report_path}", new=2)
    else:
        print("Rapport de couverture non trouvé (as-tu utilisé --cov-report=html ?)")
