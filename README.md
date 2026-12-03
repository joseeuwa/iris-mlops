# Iris species prediction API

This Flask API uses scikit-learn logistic regression to classify four Iris flower
measurements in centimeters. The bundled dataset trains the model at startup.
The unit tests check API behavior. They do not estimate classification accuracy.

- GET / shows the feature order and app version.
- POST /predict accepts {"features":[5.1,3.5,1.4,0.2]} and returns a species and version.
- GitHub Actions runs Ruff and pytest on pushes.
- Azure Pipelines runs the same checks, packages the app and deploys successful main commits.

With Python 3.12, create a virtual environment and install requirements-dev.txt.
Start locally using python -m flask --app app run in that environment.
Use bash make_predict_azure_app.sh with the deployed HTTPS URL to verify the Azure app.
