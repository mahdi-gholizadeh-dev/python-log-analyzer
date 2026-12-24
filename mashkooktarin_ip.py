result={}
with open ("server.log.txt","r") as file:
    for line in file:
        parts=line.split()
        ip=parts[0]
        status=int(parts[1])
        if status==500:
            if ip in result:
                result[ip]=result[ip]+1
            else:
                result[ip]=1
                
max_ip=""
max_count=0
for ip, count in result.items():
    if count > max_count:
        max_count=count
        max_ip=ip
        
print(f"ip mashkook:{max_ip}, bishtarin khata:{max_count}")