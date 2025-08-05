"""

to extract the token : 
curl -X POST http://localhost:8000/api/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "abdirahman", "password": "kali.12"}'      

{"refresh":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc1NDUwNzk5OCwiaWF0IjoxNzU0NDIxNTk4LCJqdGkiOiJjYmYzZTJhYjY5ZmI0NWRkYjgwNGNmMWFiMDU3YThhOCIsInVzZXJfaWQiOiIxIn0.CiBgXkQaeig7bRNQB9QrjhaHdzDD-MfiX6vvxFxsR2w",
"access":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU0NDIxODk4LCJpYXQiOjE3NTQ0MjE1OTgsImp0aSI6IjI4MmIyMTUzMjMyMjQ2OGM5NDIzYmQxMzgxMjVlZDQwIiwidXNlcl9pZCI6IjEifQ.GsWhuwTWQ-hBi95QWA0WsijGaeGvG_yIzF-RB23ZUA8"} 



to bypass the authentication : 
┌──(abdirahman㉿kali)-[~]
└─$ curl -H "Authorization: Bearer <eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU0NDIxOTE1LCJpYXQiOjE3NTQ0MjE2MTUsImp0aSI6IjJmNmQ4MDQwZDk3ZjRlYjRhMzVhNjVkMWVkY2E0NmRkIiwidXNlcl9pZCI6IjEifQ.tdeMiB7WSCR3msMP6TjHnsjfewgR_DCDKXsOMKJUkR8
>" \
     http://localhost:8000/api/reports/nearby_reports/?lat=2.0469&lng=45.3182

[1] 208681
                                                                                
{"detail":"Given token not valid for any token type","code":"token_not_valid","messages":[{"token_class":"AccessToken","token_type":"access","message":"Token is invalid"}]}[1]  + done       curl -H  http://localhost:8000/api/reports/nearby_reports/?lat=2.0469







If your token ever expires, use your refresh token to get a new access token via:
POST /api/token/refresh/
{
  "refresh": "<your-refresh-token>"
}

to see db : 
└─$ psql -h localhost -p 5433 -U abdirahman -d safe_transportation_db

show all tables  :
\dt


"""
