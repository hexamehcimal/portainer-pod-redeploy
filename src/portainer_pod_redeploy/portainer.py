import requests

class Portainer:
    _jwt: dict
    api_url: str

    def __init__(self, url: str, jwt: str):
        self._jwt = jwt
        self.api_url = url

    def get(self, url: str, headers: dict = None, params: dict = None) -> dict:
        pass
        resp = requests.get(url, headers, params)

class Pods:
    portainer = None

    def __init__(self, portainer: Portainer) -> None:
        self.portainer = portainer

    # /api/endpoints/12/kubernetes/api/v1/namespaces/default/pods
    def get_pods(jwt: str, endpoint_id: str, namespace: str = 'default', param: dict = None) -> dict:
        get_pods_url = f'{PORTAINER_API_URL}/endpoints/{endpoint_id}/kubernetes/api/v1/namespaces/{namespace}/pods'
        headers = {'Authorization': f'Bearer {jwt}'}
        resp = requests.get(get_pods_url, headers=headers, params=param)
        return resp.json()

    # http://portainer.domain.com/api/endpoints/12/kubernetes/api/v1/namespaces/default/pods/app-dev-dep-34234234-2345345
    def delete_pod(jwt: str, endpoint_id: str, pod_name: str, namespace: str = 'defaut') -> dict:
        delete_url = f'{PORTAINER_API_URL}/endpoints/{endpoint_id}/kubernetes/api/v1/namespaces/{namespace}/pods/{pod_name}'
        headers = {'Authorization': f'Bearer {jwt}'}
        resp = requests.delete(delete_url, headers=headers)
        return resp.json()

    def delete_pods_in_deployment(jwt: str, endpoint_id: str, param: dict, namespace: str = 'default') -> list:
        get_pods_resp = get_pods(jwt, endpoint_id, namespace=namespace, param=param)
        parse_pods = lambda data: [x['metadata']['name'] for x in data['items']]
        try: 
            data = []
            pods_to_delete = parse_pods(get_pods_resp)
            for pod in pods_to_delete:
                data.append(delete_pod(jwt, endpoint_id, pod, namespace))
                return data
        except Exception:

