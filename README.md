<!-- Setup commands -->
First install ollama windows application from this link :
https://ollama.com/download/windows
<!-- Then run these commands in your windows commandline -->
ollama pull llama3.2:3b
ollama pull nomic-embed-text

<!-- After that run this command for creating and run the virtual environment: -->
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

<!-- Installing necessary packages : -->
pip install -r requirements.txt


<!-- Finally run app with this command : -->
chainlit run app.py -w
