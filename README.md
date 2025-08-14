# EORA-task
Task from https://docs.google.com/document/d/1Uz79xt0oh9AsWCV4wtP6BkU1rM1A_AQpeUY0GMHaqKw/edit?tab=t.0#heading=h.nj9ftwxzoi7g

## Setup
- Install poetry with `pip install poetry`
- Install requrements with `poetry install`
- Set `API_KEY` enviroment
- Update config.ini if need it

## Launch
### Dev
Run `fastapi dev main.py`

### Productive
Run `uvicorn main:app`
#### Customize
- Add `--host=0.0.0.0` param if you want listen to all network
- Add `--port=<your needed port>` if you need another port to listen

### You can see app docs in `/docs`
