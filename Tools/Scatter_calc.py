import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([1.0, 2.0, 1.3, 3.75, 2.25])

mean_x = np.mean(x)
mean_y = np.mean(y)

print("ux:", mean_x, "uy:", mean_y)

x_tot = 0
y_tot = 0

for i in range(len(x)):
    x_tot += (x[i] - mean_x) * (y[i] - mean_y)
    y_tot += (x[i] - mean_x) ** 2

print("xtot:", x_tot, "ytot:", y_tot)

theta1 = x_tot / y_tot
theta0 = mean_y - theta1 * mean_x

print("theta1:", theta1)
print("theta0:", theta0)
print("Regression-Gleichung: %s + %s * x" % (theta0, theta1))


def rTWOlinearRegression():
    print("R2 for Linear Regression")
    ssres = 0
    sstot = 0
    for i in range(len(y)):
        ssres += (y[i] - (theta0 + theta1 * x[i])) ** 2
        sstot += (y[i] - mean_y) ** 2
    print("ssres:", ssres)
    print("sstot:", sstot)

    print("R2:", 1 - (ssres / sstot))


rTWOlinearRegression()
