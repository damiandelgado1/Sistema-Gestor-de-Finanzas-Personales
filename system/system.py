# Import the income, expenses, savings and investments data
# Import the calculations for obtain the weekly and monthly income, expenses, savings and investments
from financial import Income, Expenses, Savings, Investments
from calculate import calculate_weekly_income, calculate_monthly_income, calculate_weekly_expenses, calculate_monthly_expenses, calculate_weekly_savings, calculate_monthly_savings, calculate_weekly_investments, calculate_monthly_investments

# Enter the daily income generated, expenses carried out, savings generated and investments carried out
monday_income = float(input("Indique los Ingresos que genero el dia Lunes: "))
tuesday_income = float(input("Indique los Ingresos que genero el dia Martes: "))
wednesday_income = float(input("Indique los Ingresos que genero el dia Miercoles: "))
thursday_income = float(input("Indique los Ingresos que genero el dia Jueves: "))
friday_income = float(input("Indique los Ingresos que genero el dia Viernes: "))
saturday_income = float(input("Indique los Ingresos que genero el dia Sabado: "))
sunday_income = float(input("Indique los Ingresos que genero el dia Domingo: "))

# Enter the daily expenses carried out
monday_expenses = float(input("Indique los Gastos que realizo el dia Lunes: "))
tuesday_expenses = float(input("Indique los Gastos que realizo el dia Martes: "))
wednesday_expenses = float(input("Indique los Gastos que realizo el dia Miercoles: "))
thursday_expenses = float(input("Indique los Gastos que realizo el dia Jueves: "))
friday_expenses = float(input("Indique los Gastos que realizo el dia Viernes: "))
saturday_expenses = float(input("Indique los Gastos que realizo el dia Sabado: "))
sunday_expenses = float(input("Indique los Gastos que realizo el dia Domingo: "))

# Enter the daily savings generated
monday_savings = float(input("Indique los Ahorros que genero el dia Lunes: "))
tuesday_savings = float(input("Indique los Ahorros que genero el dia Martes: "))
wednesday_savings = float(input("Indique los Ahorros que genero el dia Miercoles: "))
thursday_savings = float(input("Indique los Ahorros que genero el dia Jueves: "))
friday_savings = float(input("Indique los Ahorros que genero el dia Viernes: "))
saturday_savings = float(input("Indique los Ahorros que genero el dia Sabado: "))
sunday_savings = float(input("Indique los Ahorros que genero el dia Domingo: "))

# Enter the daily investments carried out
monday_investments = float(input("Indique los Inversiones que realizo el dia Lunes: "))
tuesday_investments = float(input("Indique los Inversiones que realizo el dia Martes: "))
wednesday_investments = float(input("Indique los Inversiones que realizo el dia Miercoles: "))
thursday_investments = float(input("Indique los Inversiones que realizo el dia Jueves: "))
friday_investments = float(input("Indique los Inversiones que realizo el dia Viernes: "))
saturday_investments = float(input("Indique los Inversiones que realizo el dia Sabado: "))
sunday_investments = float(input("Indique los Inversiones que realizo el dia Domingo: "))

# Call the function for obtain the weekly and monthly income generated
total_weekly_income = calculate_weekly_income(monday_income, tuesday_income, wednesday_income, thursday_income, friday_income, saturday_income, sunday_income)

total_monthly_income = calculate_monthly_income(total_weekly_income)

# Call the function for obtain the weekly and monthly expenses carried out
total_weekly_expenses = calculate_weekly_expenses(monday_expenses, tuesday_expenses, wednesday_expenses, thursday_expenses, friday_expenses, saturday_expenses, sunday_expenses)

total_monthly_expenses = calculate_monthly_expenses(total_weekly_expenses)

# Call the function for obtain the weekly and monthly savings generated
total_weekly_savings = calculate_weekly_savings(monday_savings, tuesday_savings, wednesday_savings, thursday_savings, friday_savings, saturday_savings, sunday_savings)

total_monthly_savings = calculate_monthly_savings(total_weekly_savings)

# Call the function for obtain the weekly and monthly investments carried out
total_weekly_investments = calculate_weekly_investments(monday_investments, tuesday_investments, wednesday_investments, thursday_investments, friday_investments, saturday_investments, sunday_investments)

total_monthly_investments = calculate_monthly_investments(total_weekly_investments)

# Call objects for store weekly and monthly income, expenses, savings and investments data
income_data = Income(total_weekly_income, total_monthly_income)
expenses_data = Expenses(total_weekly_expenses, total_monthly_expenses)
savings_data = Savings(total_weekly_savings, total_monthly_savings)
investments_data = Investments(total_weekly_investments, total_monthly_investments)

# Display the income, expenses, savings and investments generated
print("")
print("RESUMEN DE FINANZAS PERSONALES")
print("")
print(f"Ingresos Totales generados:\n Ingresos Semanales: {income_data.total_weekly_income:.3f} | Ingresos Mensuales: {income_data.total_monthly_income:.3f}")
print("")
print(f"Gastos Totales realizados:\n Gastos Semanales: {expenses_data.total_weekly_expenses:.3f} | Gastos Mensuales: {expenses_data.total_monthly_expenses:.3f}")
print("")
print(f"Ahorros Totales generados:\n Ahorros Semanales: {savings_data.total_weekly_savings:.3f} | Ahorros Mensuales: {savings_data.total_monthly_savings:.3f}")
print("")
print(f"Inversiones Totales realizadas:\n Inversiones Semanales: {investments_data.total_weekly_investments:.3f} | Inversiones Mensuales: {investments_data.total_monthly_investments:.3f}")