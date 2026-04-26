# Travel Planner CrewAI Web Runner
 
Copy `app.py` and the `templates` folder into:
 
```bash
/root/crew-ai/travel_planner
```
 
Install Flask:
 
```bash
cd /root/crew-ai/travel_planner
uv add flask
```
 
Make sure Gemini provider is installed:
 
```bash
uv add "crewai[google-genai]"
```
 
Set your Gemini key:
 
```bash
export GEMINI_API_KEY="your-gemini-api-key"
export MODEL="gemini/gemini-2.5-flash"
```
 
Start the web app:
 
```bash
python app.py
```
 
Open:
 
```text
http://YOUR_EC2_PUBLIC_IP:8000
```
 
Safer option using SSH port forwarding:
 
```bash
ssh -L 8000:localhost:8000 root@YOUR_EC2_PUBLIC_IP
```
 
Then open:
 
```text
http://localhost:8000
```
 
