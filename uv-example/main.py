# main.py

import uvicorn
from core import config

def main():    
    uvicorn.run(app = 'app:app', host = '127.0.0.1', port = int(config.APP_PORT), reload = True) # 개발만 reload = True 허용

if __name__ == "__main__":
    main()
