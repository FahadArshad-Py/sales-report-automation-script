import csv
import datetime

sales={}

error_file=open("errors.txt","a")


with open("sales.csv","r") as file:
    reader=csv.reader(file)
    next(reader)

    for row in reader:
        try:
            product=row[1].strip()
            quantity=int(row[2].strip())
            price=float(row[3].strip())

            total=quantity*price

            if product in sales:
                sales[product]+=total
            else:
                sales[product]=total

        except(ValueError,IndexError) as e:
            time_stamp=datetime.datetime.now().strftime("%Y/%m/%d, %H:%M:%S")
            error_file.write(f"{time_stamp} | Invalid row: {row} | error: {str(e)}\n")
            continue

error_file.close()

with open(f"report{datetime.date.today()}.txt","w") as report:
    report.write("---Summary of sales---\n")
    report.write(f"Date: {datetime.date.today()}")
    report.write("----------------------\n")

    for product,total in sales.items():
        report.write(f"Product: {product} | Total Sales: {total} Rs.\n")


print("Report Generated")