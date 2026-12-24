logs = [
    {"ip": "192.168.1.1", "status": 200},
    {"ip": "192.168.1.2", "status": 500},
    {"ip": "192.168.1.1", "status": 500},
    {"ip": "192.168.1.2", "status": 500},
    {"ip": "192.168.1.3", "status": 404},
]
status_code=int(input("کد را وارد کنید:"))
def count_errors(logs,status_code):
    result={}
    for i in logs:
        if i["status"]==status_code:
            ip=i["ip"]
            if ip in result:        
                result[ip]=result[ip]+1
            else:
                result[ip]=1
                
        
    return result
    
output=count_errors(logs,status_code)
print(output)