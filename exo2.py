from datetime import datetime
from airflow.sdk import DAG, Asset
from airflow.operators.bash import BashOperator

# L'asset : un fichier sur le disque, identifié par son URI.
# C'est le lien entre les deux DAGs — le producteur le met à jour,
# le consommateur s'y abonne.
mon_fichier = Asset("file:///tmp/mon_asset.txt")

# ── DAG 1 : producteur ──────────────────────────────────────────
# Déclenchement manuel uniquement (schedule=None).
with DAG(
    dag_id="producteur_asset_bash",
    start_date=datetime(2026, 8, 27),
    schedule=None,
    catchup=False,
    tags=["exo2"],
):
    produire = BashOperator(
        task_id="produire_fichier",
        bash_command="echo 'hello' > /tmp/mon_asset.txt",
        # outlets : quand cette tâche réussit, Airflow marque
        # l'asset comme mis à jour → réveille les DAGs abonnés.
        outlets=[mon_fichier],
    )

# ── DAG 2 : consommateur ────────────────────────────────────────
# Pas d'horaire : le schedule EST l'asset. Le DAG se déclenche
# automatiquement à chaque mise à jour de mon_fichier.
with DAG(
    dag_id="consommateur_asset_bash",
    start_date=datetime(2026, 8, 27),
    schedule=[mon_fichier],
    catchup=False,
    tags=["exo2"],
):
    lire = BashOperator(
        task_id="lire_fichier",
        bash_command="cat /tmp/mon_asset.txt",
    )
