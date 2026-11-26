"""Simple local deployment script.

Copies the application files into a deployment folder and then
runs the deployed copy to prove the deployment worked.
"""
import importlib.util
import os
import shutil
from datetime import datetime

FILES_TO_DEPLOY = ["app.py", "requirements.txt"]


def deploy(target_dir):
    os.makedirs(target_dir, exist_ok=True)
    for file_name in FILES_TO_DEPLOY:
        shutil.copy(file_name, os.path.join(target_dir, file_name))
        print(f"Copied {file_name} -> {target_dir}")

    with open(os.path.join(target_dir, "deploy_log.txt"), "a") as log:
        log.write(f"Deployed at {datetime.now()}\n")

    # Load the deployed app.py and run it to verify the deployment
    spec = importlib.util.spec_from_file_location(
        "deployed_app", os.path.join(target_dir, "app.py")
    )
    deployed_app = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(deployed_app)
    print("Deployed app output:", deployed_app.greet("World"))


if __name__ == "__main__":
    target = os.environ.get(
        "DEPLOY_DIR", os.path.join(os.path.expanduser("~"), "jenkins_deploy")
    )
    deploy(target)
    print(f"Deployment successful! Files are in {target}")
