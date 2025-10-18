from random import choice, randint
start = input("Enter anything to begin your new life. ")
genders = ["male", "female"]
gender = choice(genders)
male_names = ["James", "John", "Matthew", "Jackson", "Vincent", "Joseph", "Deagan", "Logan", "Peter", "Christian", "Messiah King", "Xxayvier", "Gurt"]
female_names = ["Sarah", "Samantha", "Abigail", "MacKenzie", "Riley", "Alyssa", "Nacho", "Francine", "Lois", "Cyanide", "Cricket"]
last_names = ["Smith", "Brown", "Jones", "Johnson", "Williams", "Taylor", "Brent", "Hallewell", "Weld", "Dankworth", "Shufflebottom", "Hatman", "Chips"]
nationality = ["American", "British", "Danish", "Swedish", "German", "Brazilian", "Italian", "Swiss", "Russian", "Chinese", "Japanese", "Norwegian", "Finnish", "Chilean", "Panamanian", "Mongolian", "Indian", "Fijian", "Indo-Trinidadians"]
ethnicity = choice(nationality)
if gender == "male":
    name = choice(male_names)
else:
    name = choice(female_names)
birth_reasons = ["A", "B", "C", "D"]
reason = choice(birth_reasons)
if reason == "A":
    birth_reason = "random curiosity"
elif reason == "B":
    birth_reason = "normal conception"
elif reason == "C":
    birth_reason = "an accident"
elif reason == "D":
    birth_reason = "a college house party"
last_name = choice(last_names)
sibling_choice = randint(1,3)
if sibling_choice == 1:
    siblings = ""
    sibling = ""
    has_siblings = False
elif sibling_choice == 2:
    siblings = choice(male_names) + " " + last_name
    while siblings == name + " " + last_name:
        siblings = choice(male_names) + " " + last_name
    sibling = "brother"
    sibling_age = randint(1,20)
    has_siblings = True
elif sibling_choice == 3:
    siblings = choice(female_names) + " " + last_name
    while siblings == name + " " + last_name:
        siblings = choice(female_names) + " " + last_name
    sibling = "sister"
    sibling_age = randint(1,20)
    has_siblings = True
age = 1
alive = True
job = ""
action_success = False
money = 0
annual_salary = 0
job_record = []
criminal_record = []
possessions = ["clothes", "clothes", "clothes"]
college_major = ""
attending_college = True
job_denial_cause = ""
spouse = ""
crimes_committed = []
blacklisted = False
single = True
date = ""
years_with_job = 0
major = ""
depression = False
strength = randint(1, 100)
intelligence = randint(1, 100)
happiness = randint(1, 100)
promotion_years = 3
index = 0
clothes_price = 75
jewelry_price = 500
car_price = 10000
price_low = -10
price_max = 10
price_change = randint(price_low, price_max)
cars_owned = 0
jewelry_owned = 0
clothes_owned = 3
def item_casino():
    random = randint(1,3)
    if random == 1:
        print("You won!")
        return True
    else:
        print("You lost! loser!")
        return False
print("Welcome to a bitlife knockoff!")
print("Enter the letter of your choice for options when given choices\n")
print("Recent patch notes: \nCreated max amounts for different items, you also start out with 3 clothes now")
print("Roadmap: Will likely work on the jobs to make them better next")
print()
print()
print("You are a " + gender + " named " + name + " " + last_name + " of " + ethnicity + " ethnicity.")
print("You were the result of " + birth_reason)
if sibling == "brother":
    print("You have a brother named " + siblings + " who is " + str(sibling_age) + " years old.")
elif sibling == "sister":
    print("You have a sister named " + siblings + " who is " + str(sibling_age) + " years old.")
else:
    print("You have no siblings.")
print("Strength: " + str(strength))
print("Intelligence: " + str(intelligence))
print("Happiness: " + str(happiness))
print()
while alive == True:
    print()
    print("You have some choices:")
    options = input("A. age up\nB. crime\nC. shop\nD. job listings\nE. check profile\nF. Casino ")
    if options.lower() == "a":
        age += 1
        strength += 3
        intelligence += 3
        happiness += 3
        if job != "":
            years_with_job += 1
            if years_with_job == promotion_years:
                annual_salary *= 1.2
                promotion_years *= 2
                promotion_years = int(promotion_years)
                annual_salary = int(annual_salary)
                print("You have been promoted! Your new salary is " + str(annual_salary) + ".")
            else:
                print("Years left until promotion: " + str(promotion_years - years_with_job))
        if has_siblings == True:
            if sibling_age > 80:
                random = randint(1,4)
                if random == 4:
                    print("Your " + sibling + " " + siblings + " passed away at the age of " + str(sibling_age) + ".")
                    has_siblings = False
                else:
                    sibling_age += 1
            else:
                sibling_age += 1
        print("You are now " + str(age) + " years old.")
        money += annual_salary
        print("Your money: " + str(money) + "\n")
        strength += randint(-10, 10)
        intelligence += randint(-10, 10)
        happiness += randint(-10, 10)
        if strength > 100:
            strength = 100
        elif strength < 0:
            strength = 0
        if intelligence > 100:
            intelligence = 100
        elif intelligence < 0:
            intelligence = 0
        if happiness > 100:
            happiness = 100
        elif happiness < 0:
            happiness = 0
        print("Stats:")
        print("Strength: " + str(strength))
        print("Intelligence: " + str(intelligence))
        print("Happiness: " + str(happiness))
        if age > 80:
            strength -= 3
            intelligence -= 3
            random = randint(1,4)
            if random == 4:
                print("Died of natural causes, R.I.P")
                alive = False
            else:
                continue
        elif age == 18:
            print("Time to graduate from high school.")
            print()
            while True:
                college = input("Will you attend college? Y/N ")
                if college.lower() == "y":
                    print("How will you pay your tuition?")
                    payment = input("A. Ask your parents\nB. Take a loan out\nC. Nevermind ")
                    if payment.lower() == "a":
                        if intelligence > 50:
                            print("Your parents agreed to pay, wonderful!")
                        else:
                            print("Your parents refused to pay, sad.")
                            payment = input("B. Take a loan out\nC. Nevermind ")
                            if payment.lower() == "b":
                                print("You are now $25k in debt, but oh well, right?")
                                money -= 25000
                            else:
                                print("You choose to not attend college.")
                                break
                    elif payment.lower() == "b":
                        print("You are now $25k in debt, but oh well, right?")
                        money -= 25000
                    else:
                        print("You choose to not attend college.")
                        break
                    college = True
                    print("Your options for majors are listed below:")
                    major = input("A. History \nB. Science \nC. Computer Science \nD. Engineering ")
                    if major.lower() == "a":
                        major = "History"
                        break
                    elif major.lower() == "b":
                        major = "Science"
                        break
                    elif major.lower() == "c":
                        major = "Computer Science"
                        break
                    elif major.lower() == "d":
                        major = "Engineering"
                        break
                elif college.lower() == "n":
                    college = False
                    print("Ok, don't attend college then.")
                    break
                else:
                    print("Please choose whether or not to attend college.")
        elif age == 22 and college == True:
            print("Congratulations, you successfully graduated college! \n")
        random_event = randint(1,13)
        if random_event == 1:
            continue
        elif random_event == 2:
            if depression == False:
                print("You are now suffering from depression!")
                happiness = happiness / 3
                happiness = int(happiness)
                depression = True
            else:
                print("You are no longer suffering from depression!")
                happiness *= 2
                depression = False
        elif random_event == 10:
            if age < 18:
                print("A school bully called you fat!")
            else:
                print("Some tough guy on the street called you ugly!")
            print("What will you do?")
            decision = input("A. insult them back\nB. assault them\nC. forgive them ")
            if decision.lower() == "a":
                print("You countered by calling his mother big, he ran away crying, what a loser!")
            elif decision.lower() == "b":
                if age < 60 and strength > 40:
                    random = randint(1,3)
                    if random == 1:
                        print("You got beat up, ouch.\n")
                    elif random == 2:
                        print("You tried to run at him but he ran away.\n")
                    else:
                        print("You got your revenge, and $25 from a guy watching, was it worth it?\n")
                        money += 25
                else:
                    print("You got beat up, ouch.\n")
            else:
                print("You left them alone.")
        elif random_event == 3:
            print("You saw a dog ran away on the news")
        elif random_event == 13:
            if age > 14 and single == True:
                if gender == "male":
                    if age > 18:
                        date_first_name = choice(female_names)
                        date = date_first_name + " " + choice(last_names)
                        print("Some woman around your age named " + date + " asked you out on a date, what do you think?")
                        decision = input("Y/N ")
                    else:
                        date_first_name = choice(female_names)
                        date = date_first_name + " " + choice(last_names)
                        print("Some girl around your age named " + date + " asked you out on a date, what do you think?")
                        decision = input("Y/N ")
                else:
                    if age > 18:
                        date_first_name = choice(male_names)
                        date = date_first_name + " " + choice(last_names)
                        print("Some man around your age named " + date + " asked you out on a date, what do you think?")
                        decision = input("Y/N ")
                    else:
                        date_first_name = choice(male_names)
                        date = date_first_name + " " + choice(last_names)
                        print("Some guy around your age named " + date + " asked you out on a date, what do you think?")
                        decision = input("Y/N ")
                if decision.lower() == "y":
                    print("Congratulations! You have a date now!")
                    single = False
                else:
                    print("You turned them down.")
        elif random_event == 6 or random_event == 9 or random_event == 8 or random_event == 7:
            if single == False and spouse == "":
                if age > 18:
                    while True:
                        print("Your date " + date + " proposed!")
                        decision = input("Do you accept? Y/N ")
                        if decision.lower() == "y":
                            print("You said yes, you're getting married now!")
                            spouse = date_first_name + " " + last_name
                            break
                        elif decision.lower() == "n":
                            print("You said no, you broke up")
                            single = True
                            date = ""
                            break
                        else:
                            print("Your date proposed! What will you do?")
        if price_change < 0:
            price_change *= -1
            price_change = price_change / 10
            clothes_price *= price_change
            jewelry_price *= price_change
            car_price *= price_change
            if price_change < -5:
                price_change_modifier += 1
        elif price_change > 0:
            price_change = price_change / 10
            price_change += 1
            clothes_price *= price_change
            jewelry_price *= price_change
            car_price *= price_change
            if price_change > 5:
                price_change_modifier -= 1
        clothes_price = int(clothes_price)
        jewelry_price = int(jewelry_price)
        car_price = int(car_price)
        if clothes_price < 10:
            clothes_price = 20
            price_low += 2
            price_max += 1
        elif clothes_price > 10000:
            price_max -= 2
            price_low -= 1
        elif clothes_price > 80000:
            price_max -= 7
            price_low -= 2
        if jewelry_price < 15:
            jewelry_price = 25
            price_low += 2
            price_max += 1
        elif jewelry_price > 7500:
            price_max -= 2
            price_low -= 1
        elif jewelry_price > 100000:
            price_max -= 7
            price_low -= 2
        if car_price < 50:
            car_price = 75
            price_low += 2
            price_max += 1
        elif car_price > 90000:
            price_max -= 2
            price_low -= 1
        elif car_price > 500000:
            price_max -= 7
            price_low -= 2
        price_change = randint(price_low, price_max)
    elif options.lower() == "b":
        if age > 4:
            print("You have a few choices of crimes to commit.")
            crimes = input("A. assault\nB. Murder\nC. Theft ")
            if crimes.lower() == "a":
                print("You suckerpunch a random stranger on the street and steal $500!")
                if randint(1,3) == 1:
                    print("You got caught and were fined $750...")
                    criminal_record.append("assault")
                    crimes_committed.append("assault")
                    money -= 750
                else:
                    print("You got away! congratulations!")
                    money += 500
                    crimes_committed.append("assault")
            elif crimes.lower() == "b":
                print("You murder a rich guy.")
                if randint(1,2) == 1:
                    if randint(1,4) == 1:
                        print("You got caught and were shot...")
                        criminal_record.append("murder")
                        alive = False
                        crimes_committed.append("murder")
                    elif randint(1,3) == 2:
                        print("You almost got caught but you got away before you got noticed.\nYou managed to grab half of what you were going to before retreating.")
                        money += 10000
                        crimes_committed.append("murder")
                    else:
                        print("You were caught and got blacklisted from all jobs from now on. Sad times.")
                        blacklisted = True
                        job = ""
                        annual_salary = 0
                        crimes_committed.append("murder")
                        criminal_record.append("murder")
                else:
                    print("You got away with it...somehow")
                    money += 20000
                    crimes_committed.append("murder")
            elif crimes.lower() == "c":
                print("You pickpocket some guy and steal $300! Wonderful!")
                if randint(1,4) == 1:
                    print("You got caught and lost your gains, sad times.")
                    criminal_record.append("theft")
                    crimes_committed.append("theft")
                else:
                    print("you got away!")
                    money += 300
                    crimes_committed.append("theft")
        else:
            print("You're too young to do anything! You need to be at least 5!")
    elif options.lower() == "c":
        if age >= 10:
            print("Buy or sell?")
            action = input("A. Buy\nB. Sell ")
            if action.lower() == "a":
                print("You have: " + str(clothes_owned) + "/50 clothes, " + str(jewelry_owned) + "/30 jewelry, and " + str(cars_owned) + "/15 cars.")
                store = input("Pick something to buy: A. pair of clothes $" + str(clothes_price) + ", B. jewelry $" + str(jewelry_price) + ", C. new car $" + str(car_price) + ", enter anything else to exit. ")
                if store.lower() == "a":
                    if money >= clothes_price:
                        if clothes_owned < 50:
                            print("Enjoy your new pair of clothes!")
                            possessions.append("clothes")
                            money -= clothes_price
                            clothes_owned += 1
                        else:
                            print("You can own a maximum of 50 clothes.")
                    else:
                        print("You're broke! Get a job loser!")
                elif store.lower() == "b":
                    if money >= jewelry_price:
                        if jewelry_owned < 30:
                            print("Enjoy your new jewelry!")
                            possessions.append("jewelry")
                            money -= jewelry_price
                            jewelry_owned += 1
                        else:
                            print("You can own a maximum of 30 pieces of jewelry")
                    else:
                        print("Go get some money and maybe you can afford to look nice.")
                elif store.lower() == "c":
                    if money >= car_price:
                        if cars_owned < 15:
                            print("Enjoy your new ride!")
                            possessions.append("car")
                            money -= car_price
                            cars_owned += 1
                        else:
                            print("You can own a maximum of 15 cars.")
                    else:
                        print("Looks like it's the bicycle for you for a bit longer, huh?")
            elif action.lower() == "b":
                if len(possessions) > 0:
                    for item in possessions:
                        print(str(index) + " " + item)
                        index += 1
                    sell = input("Enter the number of the item you want to sell: ")
                    try:
                        if int(sell) < len(possessions):
                            if possessions[int(sell)] == "car":
                                money += car_price
                                print("Here's $" + str(car_price) + " for your trouble.")
                                possessions.remove("car")
                                money += car_price
                                cars_owned -= 1
                            elif possessions[int(sell)] == "jewelry":
                                print("Here's $" + str(jewelry_price) + " for your trouble")
                                possessions.remove("jewelry")
                                money += jewelry_price
                                jewelry_owned -= 1
                            elif possessions[int(sell)] == "clothes":
                                print("Here's $" + str(clothes_price) + " for your trouble")
                                possessions.remove("clothes")
                                money += clothes_price
                                clothes_owned -= 1
                        else:
                            print("Goodbye.")
                    except:
                        print("Goodbye.")
                    index = 0
        else:
            print("You're too young for that! You need to be at least 10 to buy stuff!")
    elif options.lower() == "d":
        if age > 15:
            if job == "":
                print("Pick a job, note some jobs will require levels of specialty.")
                jobs = input("A. cashier\nB. walmart employee\nC. Fast food cook\nD. amateur historian\nE. junior software developer\nF. marine biologist\nG. meteorologist\nH. engineer ")
                if jobs.lower() == "a":
                    if blacklisted == False:
                        job = "Cashier"
                        print("Congratulations! You're hired!")
                        annual_salary = 100
                        job_record.append("Cashier")
                        job_denial_cause = ""
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "b":
                    if blacklisted == False:
                        if len(criminal_record) < 10:
                            job = "Walmart Employee"
                            print("Congratulations! You're hired!")
                            annual_salary = 200
                            job_record.append("Walmart Employee")
                            job_denial_cause = ""
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "c":
                    if blacklisted == False:
                        if len(criminal_record) < 7:
                            job = "Fast Food Cook"
                            annual_salary = 400
                            print("Congratulations! You're hired!")
                            job_record.append("Fast Food Cook")
                            job_denial_cause = ""
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "d":
                    if blacklisted == False:
                        if len(criminal_record) < 3:
                            if len(job_record) > 0:
                                print("Congratulations! You're hired!")
                                job = "Amateur historian"
                                annual_salary = 600
                                job_record.append("Amateur historian")
                                job_denial_cause = ""
                            else:
                                job_denial_cause = "Lack of experience"
                        else:
                            job_denial_cause = "Criminal record"
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "e":
                    if blacklisted == False:
                        if len(criminal_record) < 2:
                            if len(job_record) > 0:
                                if major == "Computer Science":
                                    print("You're hired!")
                                    job = "Junior Software Developer"
                                    job_record.append("Junior Software Developer")
                                    annual_salary = 1000
                                    job_denial_cause = ""
                                else:
                                    job_denial_cause = "Lack of specialty"
                            else:
                                job_denial_cause = "Lack of experience"
                        else:
                            job_denial_cause = "Criminal record"
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "f":
                    if blacklisted == False:
                        if len(criminal_record) < 1:
                            if len(job_record) > 1:
                                if major == "Science":
                                    print("You're hired!")
                                    job = "Marine Biologist"
                                    job_record.append("Marine Biologist")
                                    annual_salary = 1200
                                    job_denial_cause = ""
                                else:
                                    job_denial_cause = "Lack of specialty"
                            else:
                                job_denial_cause = "Lack of experience"
                        else:
                            job_denial_cause = "Criminal record"
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "g":
                    if blacklisted == False:
                        if len(criminal_record) < 1:
                            if len(job_record) > 1:
                                if major == "Science":
                                    print("You're hired!")
                                    job = "Meteorologist"
                                    job_record.append("Meteorologist")
                                    annual_salary = 1200
                                    job_denial_cause = ""
                                else:
                                    job_denial_cause = "Lack of specialty"
                            else:
                                job_denial_cause = "Lack of experience"
                        else:
                            job_denial_cause = "Criminal record"
                    else:
                        print("You're blacklisted from all jobs!")
                elif jobs.lower() == "h":
                    if blacklisted == False:
                        if len(criminal_record) < 1:
                            if len(job_record) > 2:
                                if major == "Engineering":
                                    print("You're hired!")
                                    job = "Engineer"
                                    job_record.append("Engineer")
                                    annual_salary = 1500
                                    job_denial_cause = ""
                                else:
                                    job_denial_cause = "Lack of specialty"
                            else:
                                job_denial_cause = "Lack of experience"
                        else:
                            job_denial_cause = "Criminal record"
                    else:
                        print("You're blacklisted from all jobs!")
                if job_denial_cause == "Lack of specialty":
                    print("Application denied due to lack of specialty.")
                elif job_denial_cause == "Lack of experience":
                    print("Application denied due to lack of experience")
                elif job_denial_cause == "Criminal record":
                    print("Application denied due to your criminal record")
            else:
                print("You already have a job!")
                if years_with_job >= 1:
                    resignation = input("Would you like to resign from your job? Y/N ")
                    if resignation.lower() == "y":
                        print("Resignation successful. You are now unemployed.")
                        job = ""
                        annual_salary = 0
                        promotion_years = 3
                        years_with_job = 0
                else:
                    print("You need to stick with your job for more than a year!")
        else:
            print("You're too young for that! You need to be at least 16 to get a job!")
    elif options.lower() == "e":
        print("All information on you: \n")
        print("Name: " + name + " " + last_name)
        print("Gender: " + gender)
        print("Age: " + str(age))
        print("Money: " + str(money))
        print("Strength level: " + str(strength))
        print("Intelligence level: " + str(intelligence))
        print("Happiness level: " + str(happiness) + "\n")
        if sibling == "brother":
            if has_siblings == True:
                print("You have a brother named " + siblings + " who is " + str(sibling_age) + " years old.\n")
            else:
                print("You had a brother named " + siblings + " who was " + str(sibling_age) + " years old.\n")
        elif sibling == "sister":
            if has_siblings == True:
                print("You have a sister named " + siblings + " who is " + str(sibling_age) + " years old.\n")
            else:
                print("You had a sister named " + siblings + " who was " + str(sibling_age) + " years old.\n")
        else:
            print("You have no siblings.\n")
        if spouse != "":
            print("Your spouse: " + spouse + "\n")
        else:
            print("You are not married. \n")
        if len(criminal_record) > 0:
            print("Criminal history:")
            for i in criminal_record:
                print(i)
        else:
            print("No criminal history.")
        if len(job_record) > 0:
            print("Job history:")
            for i in job_record:
                print(i)
        if job != "":
            print("Job: " + job)
        else:
            print("You are unemployed.")
        print()
        if len(possessions) > 0:
            print("Possessions:")
            for i in possessions:
                print(i)
        else:
            print("No possessions.")
    elif options.lower() == "f":
        if age >= 21:
            print("Welcome to the casino! Would you like to gamble money or items? enter anything else to exit.")
            while True:
                gamble = input("A. money\nB. items ")
                if gamble.lower() == "a":
                    bet = int(input("Enter your bet: "))
                    if bet > money:
                        print("You can't bet more than you have!")
                    else:
                        print("Ok, spinning the wheel now.")
                        money -= bet
                        random = randint(1,10)
                        if random < 3:
                            print("You won! Your bet is doubled and returned.")
                            bet *= 2
                            money += bet
                        elif random > 3 and random < 6:
                            print("You didn't get anything, all bets returned.")
                            money += bet
                        elif random == 7:
                            print("Jackpot! Your bet is tripled and returned.")
                            bet *= 3
                            money += bet
                        else:
                            print("You lost, loser.")
                            bet = 0
                elif gamble.lower() == "b":
                    print("Which item do you want to bet on? enter anything else to exit")
                    bet = input("A. Clothes\nB. Jewelry\nC. Car ")
                    if bet.lower() == "a":
                        if "clothes" in possessions:
                            print("Ok, spinning now.")
                            if item_casino() == True:
                                possessions.append("clothes")
                            else:
                                possessions.remove("clothes")
                        else:
                            print("You don't have that!")
                    elif bet.lower() == "b":
                        if "jewelry" in possessions:
                            print("Ok, spinning now.")
                            if item_casino() == True:
                                possessions.append("jewelry")
                            else:
                                possessions.remove("jewelry")
                        else:
                            print("You don't have that!")
                    elif bet.lower() == "c":
                        if "car" in possessions:
                            print("Ok, spinning now.")
                            if item_casino() == True:
                                possessions.append("car")
                            else:
                                possessions.remove("car")
                        else:
                            print("You don't have that!")
                else:
                    break
        else:
            print("You must be 21 or older to gamble!")
print("Profile:")
print("Name: " + name + " " + last_name)
print("Gender: " + gender)
print("Age at death: " + str(age))
print("Money: " + str(money))
print("Strength level: " + str(strength))
print("Intelligence level: " + str(intelligence))
print("Happiness level: " + str(happiness) + "\n")
if sibling == "brother":
    print("You had a brother named " + siblings + " who was " + str(sibling_age) + " years old.\n")
elif sibling == "sister":
    print("You had a sister named " + siblings + " who was " + str(sibling_age) + " years old.\n")
else:
    print("You have no siblings.\n")
if len(criminal_record) > 0:
    print("Criminal history:")
    for i in criminal_record:
        print(i)
else:
    print("No criminal history.\n")
if len(crimes_committed) > 0:
    print("All crimes committed:")
    for i in crimes_committed:
        print(i)
print()
if len(job_record) > 0:
    print("Job history:")
    for i in job_record:
        print(i)
print()
if job != "":
    print("Job at death: " + job)
else:
    print("You were unemployed when you died, not because you did something, right?.")
print()
if len(possessions) > 0:
    print("Possessions at time of death:")
    for i in possessions:
        print(i)
else:
    print("No possessions to speak of, must've been broke!")