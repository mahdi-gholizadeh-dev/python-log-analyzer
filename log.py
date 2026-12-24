logs = [
    {"ip": "192.168.1.1", "status": 200},
    {"ip": "192.168.1.2", "status": 500},
    {"ip": "192.168.1.1", "status": 500},
    {"ip": "192.168.1.2", "status": 500},
    {"ip": "192.168.1.3", "status": 404},
]
result={}
for i in logs:
    if i["status"]==500:
        ip=i["ip"]
        if ip in result:        
            result[ip]=result[ip]+1
        else:
            result[ip]=1
    
print(result)