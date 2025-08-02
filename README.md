# Portainer Pod Redeploy

This is a small application to test redeploying the latest image of your application on Portainer

The idea was that during the CI/CD pipeline, you include a step to execute this tool to delete the pod of your service. Kubernetes itself will redeploy the pods using the latest image that was built

This isn't a production-ready application and was only used to mess around with the Portainer API. Portainer offers a way to handle updating your deployments to the latest image natively

Please consider looking into the Portainer docs for references on how to deploy the latest image of your application on Portainer
