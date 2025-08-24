from gradio_client import Client

client = Client("Rsnarsna/openai-gpt-oss-120b")
result = client.predict(
		api_name="/_check_login_status"
)
print(result)