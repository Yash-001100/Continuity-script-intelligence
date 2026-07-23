import requests


def analyze_with_granite(prompt):

    response = requests.post(
        "WATSONX_ENDPOINT",
        headers={
            "Authorization":
            "Bearer TOKEN"
        },
        json={

            "model_id":
            "ibm-granite-4.1",

            "input":prompt

        }
    )


    return response.json()
    