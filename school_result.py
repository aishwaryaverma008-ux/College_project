#"School Result Comparison System 
#● From: Minor 1 – Pandas & NumPy 
#● Extension: Compare results across classes/sections. 
#● Add-ons: Bar charts, summary stats. 
#● Difficulty: Easy"
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

students = []
sections = []
marks = []

section_list = ['A', 'B', 'C', 'D']

for sec in section_list:
    print(f"\nEnter marks for Section {sec} students:")
    for i in range(1, 6):
        m = int(input(f"Student {i} marks: "))
        students.append(f"{sec}{i}")
        sections.append(sec)
        marks.append(m)

df = pd.DataFrame({
    'Student': students,
    'Section': sections,
    'Marks': marks
})

print("\nStudent Result Data:")
print(df)

summary = df.groupby('Section')['Marks'].agg(['mean', 'max', 'min'])

print("\nSummary Statistics (Mean, Max, Min):")
print(summary)

summary['mean'].plot(kind='bar')
plt.xlabel("Section")
plt.ylabel("Average Marks")
plt.title("Section-wise Mean Marks Comparison")
plt.show()