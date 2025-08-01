# IBM Watsonx AI Agent – College Admission Assistant

This project connects to a deployed IBM Watsonx model and sends user messages for inference using the REST API.

##  Setup Instructions

1. Clone this repository
2. Copy the example environment file:
   bash
   cp .env.example .env
   
3. Edit `.env` to include your IBM API key and model endpoint.
4. Install dependencies:
   bash
   pip install -r requirements.txt
   
5. Run the inference script:
   bash
   python score.py
   

##  Notes

- Uses `ai_service_stream` endpoint for interactive LLM responses.
- Designed for IBM Cloud deployments via Watsonx.
- Keep your `.env` file private!

## Example Endpoint

https://us-south.ml.cloud.ibm.com/ml/v4/deployments/<aa479bb3-8380-4175-adc2-0f97bb643155>/ai_service_stream?version=2021-05-01


##  License
MIT License