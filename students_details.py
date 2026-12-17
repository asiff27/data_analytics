import pandas as pd

student = {
         "student_id":[10,11,12,13,14,15,16,17,18,19],
         "Name":["AA","BB","CC","DD","EE","FF","GG","HH","II","JJ"],
         "Age":[20,19,18,23,25,20,22,23,18,24],
         "Department":["CSE","CSE","EEE","ECE","MECH","IT","IT","CSE","AIDS","CSE"],
         "Marks":[55,45,80,56,77,30,85,90,63,81]
        }
df = pd.DataFrame(student)
print(df)
print("\n only five student: ")
print(df.head(5))
print("\n only last 3 student: ")
print(df.tail(3))
print("\n total noumber of rows and columns: ")
print(df.shape[0])
print("\n display all columns: ")
print(df.columns)
print("\n dataset information: ")
print(df.info())
print("\n average marks:")
print(df['Marks'].mean())
print("\n maximum mark:")
print(df['Marks'].max())
print("\n minimum mark:")
print(df['Marks'].min())