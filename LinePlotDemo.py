import matplotlib.pyplot as plt

students = ["Poornima", "Rishi","Anu","Ravi"]
hours = [10,8,12,6]
# Create line plot
plt.plot(students, hours, color="red",linewidth=2,linestyle="--",marker="o")

plt.xlabel("Students")
plt.ylabel("Hours")
plt.title("Students Study hours")
plt.xlabel("Student Names")
plt.ylabel("Study hours")
# Display chart
plt.show()
