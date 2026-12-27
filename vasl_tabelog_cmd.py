import sys
def analyze_logs(file_path):
    result = {}
    try:
        with open(file_path, "r") as file:
            for line in file:
                try:
                    parts = line.split()
                    url = parts[2]
                    status = int(parts[3])
                    if status == 500:
                        if url in result:
                            result[url] = result[url] + 1
                        else:
                            result[url] = 1
                except(IndexError, ValueError):
                    continue
                        
        # اینجا حلقه خواندن فایل تمام شده، حالا تحلیل نتیجه:
        max_count = 0
        max_url = ""
        for url, count in result.items():
            if count > max_count:
                max_count = count
                max_url = url
                
        print(f"بیشترین ip با تعداد خطای بیشتر {max_url} با تعداد خطای {max_count} هست.")
        return max_count, max_url

    except FileNotFoundError:
        print("خطا: فایل مورد نظر پیدا نشد.")
        return None, None
        
if len(sys.argv) >= 2:
    file_path = sys.argv[1]
    count, url = analyze_logs(file_path)
    if count is not None:
        with open("report.txt", "w") as report_file:
            report_file.write(f"bishtarin masir khata {url} ba tedad khatye {count} hast")
else:
    print("اسم فایل رو برای اجرا بفرستید:")
