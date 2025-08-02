import sys
import os
from pprint import pprint

from portainer_pod_redeploy.auth import get_jwt

PORTAINER_URL = None
PORTAINER_API_URL = None
PORTAINER_USER = None
PORTAINER_USER_PASS = None

def main(app_label, app_endpoint_id, app_namespace):
    try:
        jwt = get_jwt().get('jwt', None)
        if not jwt:
            print("Failed to get JWT")
            return 1

        data = delete_pods_in_deployment(jwt, app_endpoint_id, {"labelSelector": f'app={app_label}'}, app_namespace)
        pprint(data)
        return 0
    except Exception as ex:
        print(ex)
        return 1

if __name__ == "__main__":
    portainer_application_label = os.environ.get('PORTAINER_APP_LABEL', None)
    portainer_endpoint_id = os.environ.get('PORTAINER_ENDPOINT_ID', 12)
    portainer_app_namespace = os.environ.get('PORTAINER_APP_NAMESPACE', 'default')

    if portainer_application_label:
        print("hello")

    if not portainer_application_label:
        print("PORTAINER_APP_LABEL ENV not set")
        sys.exit(1)

    PORTAINER_URL = os.environ.get('PORTAINER_URL', None)

    if not PORTAINER_URL:
        print("PORTAINER_URL ENV not set")
        sys.exit(1)

    PORTAINER_API_URL = f'{PORTAINER_URL}/api'

    sys.exit(main(portainer_application_label, portainer_endpoint_id, portainer_app_namespace))

