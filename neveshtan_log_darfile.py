result={}
with open ("server.log.txt","r") as file:
    for line in file:
        parts=line.split()
        url=parts[2]
        status=int(parts[3])
        if status==500:
            if url in result:
                result[url]=result[url]+1
            else:
                result[url]=1
                
max_count=0
max_url=""
for url, count in result.items():
    if count>max_count:
        max_count=count
        max_url=url
print(f"بیشترین ip با تعداد خطای بیشتر {max_url} با تعداد خطای {max_count} هست.")

with open ("report.txt","w") as report_file:
    report_file.write(f"bishtarin masir khata {max_url} ba tedad khatye {max_count} hast")