import requests
import json

def chat():
    print("======================================================================")
    print("🤖 Chatbot Ollama aktif! Ketik 'exit' untuk keluar\n")

    while True:
        try:
            user_input = input("You: ")
            if user_input.lower() == 'keluar':
                print("Sampai jumpa lain waktu! 👋")
                break

            # Payload untuk Ollama API
            payload = {
                "model": "llama3.2",
                "prompt": user_input,
                "stream": False
            }

            # Kirim request ke Ollama
            response = requests.post(
                "http://localhost:11434/api/generate",
                json=payload,
                timeout=60
            )

            # Parse response
            if response.status_code == 200:
                data = response.json()
                bot_response = data.get("response", "Maaf, tidak ada response")
                print(f"Bot: {bot_response}\n")
            else:
                print(f"Error: Ollama returned status code {response.status_code}\n")

        except requests.exceptions.ConnectionError:
            print("❌ Error: Tidak bisa connect ke Ollama. Pastikan 'ollama serve' sedang running!\n")
        except requests.exceptions.Timeout:
            print("⏰ Error: Request timeout\n")
        except Exception as e:
            print(f"💥 Error: {e}\n")

if __name__ == "__main__":
    chat()