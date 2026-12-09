import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

password= input('MySQL password: ')
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="pyuser",
    password=password,
    database="giraffe"
)
df=pd.read_sql("select avg(salary) AS avg_salary, sex " \
"from employee " \
"group by sex", conn)
df=df.dropna()
x=df['sex']
y=df['avg_salary']
plt.bar(x,y)
plt.xlabel('Sex')
plt.ylabel('Employee average')
plt.title('the Average of salary by sex')
plt.grid(True)
plt.show()
print(df)
conn.close()