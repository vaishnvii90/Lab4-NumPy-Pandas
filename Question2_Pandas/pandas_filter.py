
import pandas as pd

n = int(input())

names = []
marks = []
attendance = []

for i in range(n):
    name, mark, attend = input().split()

    names.append(name)
    marks.append(int(mark))
    attendance.append(int(attend))


df = pd.DataFrame({
    "name": names,
    "marks": marks,
    "attendance": attendance
})


eligible = df[
    (df["marks"] >= 60) &
    (df["attendance"] >= 75)
]


eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")

    for index, row in eligible.iterrows():
        print(
            f"{row['name']} {row['marks']} {row['attendance']}"
        )

print("Total Eligible:", len(eligible))
