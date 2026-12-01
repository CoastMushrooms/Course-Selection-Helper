''''
This program looks through the text file and gets the NJIT CS
courses and credit info, then compares it to the student's completed courses
to determine what they need to do. 
'''

# information about the user
# hasMinor = False
# numberOfMinors = 0
# minors = []
# numberOfMajors = 0
# majors = []
isUndeclared = False

#information about the user's courses and credits
completedCourses = []
numberOfCompletedCourses = 0
honorsCoursesTaken = 0
hasHonorsCredits = False
academicInterests = []
numberOfCredits = 0

# information about user enrollment and other student catgories
maxCredits = 0
enrollmentStatus = ""
isPartTime = False
isFullTime = False
reconsiderEnrollment = False

# stored information about offered courses
allCourses = []
courseNames = []
courseCredits = []
coursePrerequisites = []
eligibleMajors = []
programRequirements = []
courseProfessors = []
availableSemesters = []
courseSections = []
courseTimes = []
honorsSections = []

# information about what users need to get done
requiredCourses = []
generalEducationRequirements = []
majorRequirements = []
# minorRequirements = []
trackRequirements = []
remainingRequirements = []
completedRequirements = []

'''
# course information provided to user of what elective information and types they need
allElectives = []
electivesByCategory = []
selectedElectives = []
electivesToRecommend = []
electiveRequirements = []
numberOfElectivesNeeded = 0
'''

# courses the user is recommended to take and eligible to take
eligibleCourses = []
recommendedCourses = []
recommendedGenEdCourses = []
recommendedMajorCourses = []
# recommendedMinorCourses = []
recommendedTrackCourses = []
coursesToTake = []
coursesWithCredit = []

selectedCourses = []
swappedCourses = []
numberOfCoursesToSwap = 0
totalSelectedCredits = 0
remainingCredits = 0

# schedule builder 
schedule = []
selectedSections = []
currentCourse = ""
currentSection = ""
courseStartTime = []
courseEndTime = []
scheduleConflict = False
hasTimeConflict = False
isWithinCreditLimit = True
scheduleComplete = False

# counters
userInput = ""
isValid = False
loopCounter = 0
courseCounter = 0
electiveCounter = 0
# minorCounter = 0
majorCounter = 0
swapCounter = 0

# program running variables
continueProgram = True
restartQuestions = False
userWantsScheduleBuilder = False
userWantsToSwap = False
userWantsToReconsider = False

def is_valid(user_input, valid_options):
    '''global check if choices matches allowed option'''
    for option in valid_options:
        if user_input.upper() == option.upper():
            return True
    return False

def load_course_data():
    '''load information from file'''
    all_courses = []
    try:
        course_file = open("CS Major Courses.txt", "r")
        lines = course_file.readlines()
        course_file.close()

        if len(lines) == 0:
            print("Course data file is empty: CS Major Courses.txt")
            return all_courses

        line_number = 0
        while line_number < len(lines):
            line = lines[line_number].strip()
            line_number += 1
            
            if line == "":
                continue
                
            parts = []
            for part in line.split(","):
                parts.append(part.strip())

            if len(parts) < 3:
                print("Skipping malformed course row", line_number)
                continue

            course_code = parts[0]
            try:
                credits = int(parts[1])
            except ValueError:
                print("Skipping course with invalid credits on row", line_number)
                continue

            course_name = parts[2]
            prerequisites_list = []
            course_tags = []
            i = 3
            while i < len(parts):
                if parts[i] != "":
                    if parts[i].startswith("TAG:"):
                        course_tags.append(parts[i][4:])
                    else:
                        prerequisites_list.append(parts[i])
                i += 1
                
            if len(course_tags) == 0:
                course_tags.append("CORE")
            all_courses.append([course_code, credits, course_name, prerequisites_list, course_tags])
    
    except FileNotFoundError:
        print("Course data file not found: CS Major Courses.txt")    
    
    return all_courses

def get_user_info():
    '''get student info'''
    print("Welcome to the NJIT CS Course Advisor!")
    '''info in'''
    name = input("Enter your name: ")
    while name=='':
        name=input('Invalid input. Please enter your name: ')
    
    scholar = input("Are you a Dorman Scholar, Dean Scholar, or Neither? ")
    '''forces a decision'''
    while not is_valid(scholar, ["Dorman", "Dean", "Neither"]):
        scholar = input("Invalid input. Enter Dorman, Dean, or Neither: ")

    is_scholar = False
    track_name = ""

    if scholar.lower() == "dorman":
        '''if dorman scholar, only let those in multidisciplinary track to use program'''
        is_scholar = True
        track_name = input('Only multidisciplinary Dorman scholars are eligible for this program. Are you in the multidisciplinary track? (yes/no): ').strip().lower()
        while track_name != 'yes':
            reconsider = input('You indicated that you are not in the multidisciplianary track, meaning you are ineligible for this program. Would you like to reconsider? (yes/no): ').strip().lower()
            if reconsider == 'yes':
                track_name = input('Only multidisciplinary Dorman scholars are eligible for this program. Are you in the multidisciplinary track? (yes/no): ').strip().lower()
            else:
                print('Your track is not supported by our program. Thank you.')
                return None
        track_name = 'multidisciplinary'
    
    elif scholar.lower() == "dean":
        is_scholar = True
        track_name = 'dean'
    
    '''only allow CS majors to use'''
    major = input("This application is only for CS majors. Are you a CS major? Enter yes or no: ").lower()
    while major!='yes':
        reevaluate=input("Invalid major. This program is only for CS majors. Would you like to reconsider? Enter yes or no: ").strip().lower()
        if reevaluate=='yes':
            major=input("This program is only for CS majors. Are you a CS major? Enter yes or no: ").strip().lower()
        else: 
            print('Your major is not eligible for our program. Thank you.')
            return None
    major='CS'

    '''
    while not is_valid(major, ["CS"]):
        major = input("Invalid major. Enter CS: ").upper()
    '''

    '''tuple with all this info'''
    return name, scholar, is_scholar, track_name, major

def get_user_interests():
    '''collect elective interests'''
    print("\nElective interest choices: AI_LR, AI_SYS, CYBER, CS300, TECH200, TECH300, GER_HH200, GER_HH300, GER_SOCIAL, GER_HSS, FREE")
    answer = input("Enter one or more choices separated by commas, or NONE: ").strip().upper()
    valid_interests = ["AI_LR", "AI_SYS", "CYBER", "CS300", "TECH200", "TECH300", "GER_HH200", "GER_HH300", "GER_SOCIAL", "GER_HSS", "FREE"]

    while True:
        selected_interests = []
        is_valid_answer = True
        if answer == "NONE":
            return []

        for interest in answer.split(","):
            interest = interest.strip()
            if interest not in valid_interests:
                is_valid_answer = False
            elif interest not in selected_interests:
                selected_interests.append(interest)

        if is_valid_answer and len(selected_interests) > 0:
            return selected_interests

        answer = input("Invalid choices. Enter listed choices separated by commas, or NONE: ").strip().upper()

def grade_meets_minimum(grade, minimum_grade):
    '''check whether a course grade meets its minimum'''
    grades = ["F", "D-", "D", "D+", "C-", "C", "C+", "B-", "B", "B+", "A-", "A", "A+"]
    grade = grade.upper()
    if grade in ["AP", "TRANSFER", "T"]:
        return True
    if grade not in grades:
        return False
    return grades.index(grade) >= grades.index(minimum_grade)

def get_completed_courses(is_scholar, all_courses, track_name=None):
    '''get completed courses'''
    completed_courses = []
    in_progress_courses = []
    if track_name is None:
        track_name = ""
    track_name = track_name.strip().lower()

    num_completed = input("How many courses have completed, in-progress, or AP/transfer credit do you have? ").strip()
    while not num_completed.isdigit():
        num_completed=input('Invalid input. Enter an integer number of completed courses: ').strip()
    num_completed=int(num_completed)
    

    if is_scholar and num_completed > 0:
        '''ask for honors courses taken'''
        '''if dean, ask for YWCC honors courses taken'''
        if track_name == 'dean':
            honors_taken = input('How many YWCC honors courses have you taken? ')
        else:
            honors_taken = input("How many honors courses have you taken? ")
        while not honors_taken.isdigit():
            honors_taken=input('Invalid input. Enter an integer. How many honors courses have you taken?').strip()
        honors_taken=int(honors_taken)
    else:
        honors_taken = 0

    for i in range(num_completed):
        '''loop that adds completed courses in'''
        courseName = input("Enter completed course code (example: CS 100) (physics example: PHYS 111 and 111A): ").strip().upper()
        confirm=input(f'You entered course {courseName} please confirm if it is correct (yes/no): ').strip().lower()
        while confirm!='yes':
            courseName = input("Re-enter completed course code (example: CS 100) (physics example: PHYS 111 and 111A): ").strip().upper()
            confirm=input(f'You entered course {courseName} please confirm if it is correct (yes/no): ').strip().lower()
        course_status = input("Is this course completed or in progress? ").strip().lower()
        while course_status not in ["completed", "in progress"]:
            course_status = input("Enter completed or in progress: ").strip().lower()

        grade = ""
        if course_status == "completed":
            if courseName == "CS 100":
                grade = input("Enter the final grade (CS 100 requires B or better; or enter AP/TRANSFER): ").strip().upper()
            else:
                grade = input("Enter the final grade (A through F, AP, or TRANSFER): ").strip().upper()
            while grade not in ["A", "A-", "A+", "B", "B-", "B+", "C", "C-", "C+", "D", "D-", "D+", "F", "AP", "TRANSFER", "T"]:
                grade = input("Invalid grade. Enter a final grade, AP, or TRANSFER: ").strip().upper()

        course_found = False
        for course in all_courses:
            if courseName == course[0].upper():
                course_record = [course[0], course[1], course[2], course[3], course[4]]
                if course_status == "completed":
                    course_record.append(grade)
                    completed_courses.append(course_record)
                else:
                    in_progress_courses.append(course_record)
                course_found = True
                break
        if not course_found:
            credits = input("This course is not in the required-course list. Enter its credits (or 0 if unknown): ").strip()
            while not credits.isdigit():
                credits = input("Invalid input. Enter a non-negative number of credits: ").strip()
            course_tags = ["OPTION"]
            major_category = input("If approved as a CS major elective, enter CS300, TECH200, TECH300, or NONE: ").strip().upper()
            while major_category not in ["CS300", "TECH200", "TECH300", "NONE"]:
                major_category = input("Enter CS300, TECH200, TECH300, or NONE: ").strip().upper()
            if major_category != "NONE":
                course_tags.append(major_category)
            is_free_elective = input("Can this course count as an approved free elective? (yes/no): ").strip().lower()
            while is_free_elective not in ["yes", "no"]:
                is_free_elective = input("Invalid input. Enter yes or no: ").strip().lower()
            if is_free_elective == "yes":
                course_tags.append("FREE")
            course_record = [courseName, int(credits), "Other course", [], course_tags]
            if course_status == "completed":
                course_record.append(grade)
                completed_courses.append(course_record)
            else:
                in_progress_courses.append(course_record)

    has_history_ger = False
    for course in completed_courses:
        if "GER_HH200" in course[4]:
            has_history_ger = True

    if not has_history_ger:
        has_history_ger = input("Have you completed a History and Humanities GER 200-level course? (yes/no): ").strip().lower()
        while has_history_ger not in ("yes", "no"):
            has_history_ger = input("Invalid input. Enter yes or no: ").strip().lower()
        if has_history_ger == "yes":
            completed_courses.append(["HIST/HUM GER 200", 3, "History and Humanities GER 200-level", [], ["GER_HH200"], "TRANSFER"])


    '''ask dorman scholars for honors courses taken to see how far they are in the multidisciplinary requirements'''
    honorsCourses=[]

    if track_name == 'multidisciplinary' and honors_taken>0:
        for course in range(honors_taken):
            honorsCourse=input('Please specify your completed honors course code (example: CS 100)').strip().upper()
            while len(honorsCourse.split()) < 2 or not honorsCourse.split()[1][0].isdigit():
                honorsCourse=input('Invalid. Please enter in the format CS 100: ').strip().upper()
            confirmHonors=input(f'You entered course {honorsCourse} please confirm if it is correct (yes/no): ').strip().lower()
            while confirmHonors!='yes':
                honorsCourse = input("Re-enter completed honors course code (example: CS 100)").strip().upper()
                while len(honorsCourse.split()) < 2 or not honorsCourse.split()[1][0].isdigit():
                    honorsCourse=input('Invalid. Please enter in the format CS 100: ').strip().upper()
                confirmHonors=input(f'You entered course {honorsCourse} please confirm if it is correct (yes/no): ').strip().lower()
            honorsCourses.append(honorsCourse)

    '''determine progress with multidisciplinary track requirements'''
    if track_name == 'multidisciplinary':
        groupA=0
        groupB=0
        groupC=0
        groupD=0
        for course in honorsCourses:
            if course.endswith("HM"):
                course = course[:-2].rstrip()

            if course.endswith("H"):
                course = course[:-1].rstrip()
                    
            if 'ENGL 102' in course:
                groupA+=1

            elif 'HIST' in course or 'PHIL' in course or 'STS' in course or 'ENGL' in course:
                groupB_split=course.split()
                if int(groupB_split[1])>=300 and int(groupB_split[1])<=499:
                    groupB+=1
                else:
                    groupA+=1
                        
            elif 'MGMT 390' in course or 'IE 492' in course:
                groupB+=1
                         
            elif 'HSS' in course:
                groupC_split=course.split()
                if int(groupC_split[1])>=403 and int(groupC_split[1])<=408:
                    groupC+=1
                else:
                    groupA+=1
                        
            elif course=='CS 491':
                groupD=1

            else:
                groupA+=1
                
        if groupB>1:
            groupA+=groupB-1
            groupB=1

        if groupC>1:
            groupA+=groupC-1
            groupC=1
            
        groupA_supplement=input('How many second major and graduate courses have you taken that count toward your honors requirement? (Only up to 2 for each & enter the total number): ').strip()
        while not groupA_supplement.isdigit():
            groupA_supplement=input('Invalid input. How many second major and graduate courses have you taken that count toward your honors requirement? (Only up to 2 for each & enter the total number): ').strip()
        groupA_supplement=int(groupA_supplement)
        if groupA_supplement>4:
            groupA_supplement=4
        groupA+=groupA_supplement

    '''
    if track=='medical humanities':
        for course in honorsCourses:
                
    if track=='global studies':
        for course in honorsCourses:
                
    if track=='leadership & civic engagement':
        for course in honorsCourses:
    '''
    honorsRemaining={}
    '''
    if track=='medical humanities':
        milestone=input('Any approved milestone experiences: research, study abroad, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:')
    else: 
        milestone=input('Any approved milestone experiences: research, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:')
    '''
    
    '''ask for milestones to determine remaining honors requirement'''
    honorsRemoved=0
    
    if track_name == 'multidisciplinary':
        milestone=input('Any approved milestone experiences: research, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:').strip().lower()
        while milestone not in ('yes', 'no'):
            milestone=input('Invalid input. Enter yes or no: ').strip().lower()

        if milestone=='yes':
            honorsRemoved=input('How many honors courses can you remove?').strip()
            while not honorsRemoved.isdigit():
                honorsRemoved=input('Invalid input. How many honors courses can you remove? ').strip()
            honorsRemoved=int(honorsRemoved)
        
        if honorsRemoved>4:
            honorsRemoved=4
        groupA+=honorsRemoved
            
        req_groupA=8
        req_groupB=1
        req_groupC=1
        req_groupD=1

        req_groupA-=groupA
        req_groupB-=groupB
        req_groupC-=groupC
        req_groupD-=groupD

        if req_groupA<0:
            req_groupA=0

        if req_groupD==1:
           req_groupD='CS 491'

        honorsRemaining={'A':req_groupA,'B':req_groupB,'C':req_groupC,'D':req_groupD}

    elif track_name == 'dean':
        deanRemaining = 3
        deanRemaining -= honors_taken
        deanHonors = ''
        for courseAmt in range(deanRemaining):
            honorsRemaining[courseAmt+1] = deanHonors

    return completed_courses, in_progress_courses, honors_taken, honorsRemaining

def get_max_credits(is_scholar):
    '''get max creds'''
    keep_asking = True

    while keep_asking:
        max_credits_input = input("Maximum credits you want to take next semester: ").strip()
        while not max_credits_input.isdigit():
            max_credits_input = input("Invalid input. Enter a positive integer: ").strip()
        max_credits = int(max_credits_input)

        '''part timers'''
        if max_credits < 12:
            if is_scholar:
                answer = input("You may lose Scholar eligibility. Reconsider? (yes/no): ")
            else:
                answer = input("You will be considered part-time. Reconsider? (yes/no): ")
            if answer.lower() == "no":
                keep_asking = False
        '''overtimers'''
        elif max_credits > 19 or (max_credits > 17 and not is_scholar):
            answer = input("You may have to pay extra overload tuition. Reconsider? (yes/no): ").strip().lower()
            if answer.lower() == "no":
                keep_asking = False
        '''normal student'''
        else:
            keep_asking = False

    return max_credits

def course_is_in_progress(required_course, in_progress_courses):
    if "CORE_COMM" in required_course[4]:
        for in_progress_course in in_progress_courses:
            if in_progress_course[0].upper() in ["COM 312", "COM 313"]:
                return True

    for in_progress_course in in_progress_courses:
        if in_progress_course[0].upper() == required_course[0].upper():
            return True
    return False

def find_remaining_courses(all_courses, completed_courses, in_progress_courses):
    '''find courses uncompleted'''
    remaining_courses = []
    '''checks each in list'''
    communication_course_added = False
    for course in all_courses:
        is_required_course = "CORE" in course[4]
        is_communication_option = "CORE_COMM" in course[4] and not communication_course_added
        if is_communication_option:
            communication_course_added = True
        if (is_required_course or is_communication_option) and not course_is_complete(course, completed_courses) and not course_is_in_progress(course, in_progress_courses):
            remaining_courses.append(course)

    return remaining_courses

def course_is_complete(required_course, completed_courses):
    '''check whether a course satisfies the degree requirement'''
    if "CORE_COMM" in required_course[4]:
        for completed_course in completed_courses:
            if completed_course[0].upper() in ["COM 312", "COM 313"]:
                if len(completed_course) > 5 and grade_meets_minimum(completed_course[5], "C"):
                    return True
        return False

    for completed_course in completed_courses:
        if completed_course[0].upper() == required_course[0].upper():
            if required_course[0].upper() == "CS 100":
                if len(completed_course) > 5 and grade_meets_minimum(completed_course[5], "B"):
                    return True
            else:
                return True
    return False

def determine_standing(completed_courses):
    '''determine academic standing based on number of completed credits'''
    completedCredits = 0
    for course in completed_courses:
        completedCredits += course[1]
    if completedCredits <= 28:
        return "Freshman"
    elif completedCredits <= 56:
        return "Sophomore"
    elif completedCredits <= 90:
        return "Junior"
    else:
        return "Senior"

def prerequisites_complete(checkingCourse, completed_courses):
    '''check if prerequisites for a course are completed and have correct standing'''
    prerequisitesList = checkingCourse[3]
    if prerequisitesList == ["Check for Prerequisites"]:
        return False
    for prerequisite in prerequisitesList:
        if prerequisite.upper().startswith("COREQ:"):
            continue
        prerequisiteFound = False
        
        alternatives = prerequisite.split("|")
        for alternative in alternatives:
            if alternative.strip().upper() == "HIST/HUM GER 200":
                for course in completed_courses:
                    if "GER_HH200" in course[4] and len(course) > 5 and grade_meets_minimum(course[5], "C"):
                        prerequisiteFound = True
                continue
                
            for course in completed_courses:
                if course[0].upper() == alternative.strip().upper():
                    minimum_grade = "B" if alternative.strip().upper() == "CS 100" else "C"
                    if len(course) > 5 and grade_meets_minimum(course[5], minimum_grade):
                        prerequisiteFound = True

        if not prerequisiteFound:
            return False
    
    if checkingCourse[0] == "YWCC 207":
        if determine_standing(completed_courses) not in ["Sophomore", "Junior"]:
            return False    
    return True

def course_is_in_list(course_code, courses):
    '''check whether a course code is in a list of courses'''
    for course in courses:
        if course[0].upper() == course_code.upper():
            return True
    return False

def build_course_bundle(course, remaining_courses, completed_courses, recommended_courses):
    '''add courses that must be taken at the same time'''
    course_bundle = [course]
    current_index = 0

    while current_index < len(course_bundle):
        current_course = course_bundle[current_index]
        if not prerequisites_complete(current_course, completed_courses):
            return []

        for requirement in current_course[3]:
            if not requirement.upper().startswith("COREQ:"):
                continue

            alternatives = requirement[6:].split("|")
            corequisite_found = False
            for alternative in alternatives:
                alternative = alternative.strip()
                if course_is_in_list(alternative, completed_courses):
                    corequisite_found = True
                elif course_is_in_list(alternative, recommended_courses):
                    corequisite_found = True
                elif course_is_in_list(alternative, course_bundle):
                    corequisite_found = True

            if not corequisite_found:
                for alternative in alternatives:
                    alternative = alternative.strip()
                    for possible_course in remaining_courses:
                        if possible_course[0].upper() == alternative.upper():
                            if not course_is_in_list(alternative, course_bundle):
                                course_bundle.append(possible_course)
                            corequisite_found = True
                            break
                    if corequisite_found:
                        break

            if not corequisite_found:
                return []

        current_index += 1

    return course_bundle

def recommend_courses(remaining_courses, max_credits, completed_courses):
    '''recommend courses based on creds'''
    recommended_courses = []
    total_credits = 0

    '''add them in if fits the conditions'''
    for course in remaining_courses:
        if course_is_in_list(course[0], recommended_courses):
            continue

        course_bundle = build_course_bundle(course, remaining_courses, completed_courses, recommended_courses)
        if len(course_bundle) == 0:
            continue

        bundle_credits = 0
        for bundle_course in course_bundle:
            if not course_is_in_list(bundle_course[0], recommended_courses):
                bundle_credits += bundle_course[1]

        if total_credits + bundle_credits <= max_credits:
            for bundle_course in course_bundle:
                if not course_is_in_list(bundle_course[0], recommended_courses):
                    recommended_courses.append(bundle_course)
            total_credits += bundle_credits

    return recommended_courses, total_credits

'''determine suggested honors courses'''
honors  = [
    "ENGL 102", "CS 100", "CS 114", "CS 491", "COM 312", "COM 313", "IS 350",
    "MATH 111", "MATH 222", "MATH 333", "PHYS 111",
    "HIST 213", "PSY 210", "STS 201", "STS 205", "STS 221", "EPS 202",
    "HIST 329", "STS 308", "STS 312", "STS 315", "STS 325", "STS 363", "STS 364",
    "HSS 404", "HSS 407", "MGMT 390", "IE 492",
]
honorsB = ["HIST 329", "STS 308", "STS 312", "STS 315", "STS 325", "STS 363", "STS 364", "MGMT 390", "IE 492"]
honorsC = ["HSS 404", "HSS 407"]

def recommend_honors(honorsRemaining, completed_courses, in_progress_courses, recommended_courses, track_name):
    suggested = {}
    if not honorsRemaining:
        return suggested
        
    completed = []
    recommended = []
    organize = []
    
    for course in completed_courses:
        completed.append(course[0].upper())
    for course in in_progress_courses:
        completed.append(course[0].upper())
    for course in recommended_courses:
        recommended.append(course[0].upper())

    if track_name == 'multidisciplinary':
        if 'B' in honorsRemaining and honorsRemaining['B']:
            suggested['B'] = []
            suggested['B unused'] = []
            for course in honorsB:
                if course not in completed:
                    if course in recommended:
                        suggested['B'].append(course)
                        organize.append(course)
                    else: suggested['B unused'].append(course)
        
    if 'C' in honorsRemaining and honorsRemaining['C']:
        suggested['C'] = []
        suggested['C unused'] = []
        for course in honorsC:
            if course not in completed:
                if course in recommended:
                    suggested['C'].append(course)
                    organize.append(course)
                else:
                    suggested['C unused'].append(course)
                    
    if 'D' in honorsRemaining and honorsRemaining['D']:
        suggested['D'] = ['CS 491']
        organize.append('CS 491')

    if 'A' in honorsRemaining and honorsRemaining['A']>0:
        suggested['A'] = []
        for course in recommended:
            if course in honors and course not in organize:
                suggested['A'].append(course)

    '''recommend YWCC honors courses only for Dean scholars'''
    if track_name == "dean":
        suggested['dean'] = []
        suggested['dean unused'] = []
        for course in honors:
                if course.startswith('CS') or course.startswith('IS') or course.startswith('IT') or course.startswith('DS') or course.startswith('YWCC'):
                    if course not in completed:
                        if course in recommended:
                            suggested['dean'].append(course)
                        else:
                            suggested['dean unused'].append(course)
    
    return suggested

'''display suggested honors courses'''
def display_honors(suggested, honorsRemaining):
    if len(suggested) == 0:
        return
        
    if 'dean' in suggested:
        print('\nHONORS COURSES (check schedule for courses ending in H)')
        print('You still need', len(honorsRemaining), 'honors course(s) offered by YWCC.')
        if len(suggested['dean']) > 0:
            print('Planned courses:',', '.join(suggested['dean']))
        if len(suggested['dean unused']) > 0:
            print("Other YWCC honors courses (check prerequisites):",", ".join(suggested['dean unused']))
        return

    print('\nHONORS COURSES (check schedule for courses ending in H or HM)')

    if 'A' in suggested:
        print('\nGroup A: you still need', honorsRemaining['A'], 'course(s), choose any honors course')
        if len(suggested['A']) > 0:
            print('    Planned courses:',', '.join(suggested['A']))

    if 'B' in suggested: 
        print('\nGroup B: you still need', honorsRemaining['B'], 'course(s)')
        if len(suggested['B']) > 0:
            print('    Planned courses:',', '.join(suggested['B']))
        if len(suggested['B unused']) > 0:
            print('    Other courses:',', '.join(suggested['B unused']))
            
    if 'C' in suggested: 
        print('\nGroup C: you still need', honorsRemaining['C'], 'course(s)')
        if len(suggested['C']) > 0:
            print('    Planned courses:',', '.join(suggested['C']))
        if len(suggested['C unused']) > 0:
            print('    Other courses:',', '.join(suggested['C unused']))

    if 'D' in suggested:
        print('\nGroup D: you still need to take the capstone, CS 491')
    
'''return the unfilled elective and GER credit requirements'''
def get_remaining_elective_credits(completed_courses, in_progress_courses):
    remaining = {
        "CS300": 15,
        "TECH200": 3,
        "TECH300": 3,
        "GER_HH200": 3,
        "GER_HH300": 6,
        "GER_SOCIAL": 3,
        "GER_HSS": 3,
        "FREE": 3
    }
    category_order = ["CS300", "TECH300", "TECH200", "GER_HH200", "GER_HH300", "GER_SOCIAL", "GER_HSS", "FREE"]
    counted_courses = []

    for student_course in completed_courses + in_progress_courses:
        if course_is_in_list(student_course[0], counted_courses):
            continue
        counted_courses.append(student_course)
        if len(student_course) < 5:
            continue
        if len(student_course) > 5 and student_course[5] == "F":
            continue

        for category in category_order:
            if category in student_course[4] and remaining[category] > 0:
                remaining[category] -= student_course[1]
                if remaining[category] < 0:
                    remaining[category] = 0
                break

    return remaining

def get_elective_category(course, interest, remaining):
    '''choose an elective category that the course can satisfy'''
    if interest in ["AI_LR", "AI_SYS", "CYBER"]:
        if interest not in course[4]:
            return ""
        for category in ["CS300", "TECH300", "TECH200"]:
            if category in course[4] and remaining[category] > 0:
                return category
        return ""

    if interest in course[4] and interest in remaining and remaining[interest] > 0:
        return interest
    return ""

def recommend_elective_courses(all_courses, completed_courses, in_progress_courses, core_recommendations, interests, max_credits, remaining):
    '''recommend courses that match interests and remaining requirement slots'''
    recommended = []
    total_credits = 0
    elective_courses = []
    for course in all_courses:
        if "OPTION" in course[4]:
            elective_courses.append(course)

    for interest in interests:
        for course in elective_courses:
            if course_is_in_list(course[0], completed_courses) or course_is_in_list(course[0], in_progress_courses):
                continue
            if course_is_in_list(course[0], core_recommendations) or course_is_in_list(course[0], recommended):
                continue

            category = get_elective_category(course, interest, remaining)
            if category == "":
                continue

            course_bundle = build_course_bundle(course, elective_courses, completed_courses, core_recommendations + recommended)
            if len(course_bundle) == 0:
                continue

            bundle_credits = 0
            for bundle_course in course_bundle:
                if not course_is_in_list(bundle_course[0], recommended):
                    bundle_credits += bundle_course[1]

            if total_credits + bundle_credits > max_credits:
                continue
            if remaining[category] < bundle_credits:
                continue

            if course[0].upper().endswith("485"):
                current_courses = completed_courses + in_progress_courses + core_recommendations + recommended
                special_topics_credits = 0
                cs_special_topics_credits = 0
                for current_course in current_courses:
                    if current_course[0].upper().endswith("485"):
                        special_topics_credits += current_course[1]
                        if current_course[0].upper() == "CS 485":
                            cs_special_topics_credits += current_course[1]
                if special_topics_credits + course[1] > 6:
                    continue
                if course[0].upper() != "CS 485" and special_topics_credits + course[1] > 3 and cs_special_topics_credits < 3:
                    continue

            if "COOP" in course[4]:
                current_courses = completed_courses + in_progress_courses + core_recommendations + recommended
                coop_credits = 0
                for current_course in current_courses:
                    if "COOP" in current_course[4]:
                        coop_credits += current_course[1]
                if coop_credits + course[1] > 3:
                    continue

            for bundle_course in course_bundle:
                if not course_is_in_list(bundle_course[0], recommended):
                    recommended.append(bundle_course)
            total_credits += bundle_credits
            remaining[category] -= bundle_credits

    return recommended, total_credits

def display_elective_requirements(remaining):
    '''list the remaining requirement credits'''
    requirement_names = {
        "CS300": "CS electives at 300 level or above",
        "TECH200": "CS/IS/IT/DS elective at 200 level or above",
        "TECH300": "CS/IS/IT/DS elective at 300 level or above",
        "GER_HH200": "History and Humanities GER at 200 level",
        "GER_HH300": "History and Humanities GER at 300 level or above",
        "GER_SOCIAL": "Social Science GER",
        "GER_HSS": "HSS Senior Seminar GER",
        "FREE": "General/free elective"
    }
    print("\nREMAINING ELECTIVE AND GER REQUIREMENTS")
    for category in requirement_names:
        print(requirement_names[category] + ":", remaining[category], "credits")

def display_elective_options(all_courses, interests, completed_courses, in_progress_courses, recommended_courses, remaining):
    '''show matching options that cannot be prerequisite-checked from the data'''
    if len(interests) == 0:
        return

    print("\nPOTENTIAL ELECTIVE OPTIONS")
    found_option = False
    for course in all_courses:
        if "OPTION" not in course[4]:
            continue
        if course_is_in_list(course[0], completed_courses) or course_is_in_list(course[0], in_progress_courses):
            continue
        if course_is_in_list(course[0], recommended_courses):
            continue

        matches_interest = False
        for interest in interests:
            if get_elective_category(course, interest, remaining) != "":
                matches_interest = True
        if not matches_interest:
            continue

        found_option = True
        print(course[0], "-", course[2], "(" + str(course[1]) + " credits)")
        if course[3] == ["Check for Prerequisites"]:
            print("  Prerequisites: not verified in the course data")
        else:
            for requirement in course[3]:
                if requirement.upper().startswith("COREQ:"):
                    print("  Co-requisite:", requirement[6:].replace("|", " or "))
                else:
                    print("  Prerequisite:", requirement.replace("|", " or "))

    if not found_option:
        print("No listed options match the selected interests and remaining requirement slots.")

def display_courses(recommended_courses, total_credits, heading="RECOMMENDED COURSES"):
    '''display recommended courses'''
    print("\n" + heading)

    if len(recommended_courses) == 0:
        print("No verified courses can be recommended within the credit limit.")
        return
    for course in recommended_courses:
        print("\nCourse:", course[0])
        print("Course Name:", course[2])
        print("Credits:", course[1])
        for requirement in course[3]:
            if requirement.upper().startswith("COREQ:"):
                print("Co-requisite(s):", requirement[6:].replace("|", " or "))
            else:
                print("Prerequisite(s):", requirement.replace("|", " or "))
        print("Categories:", ", ".join(course[4]))

    print("\nTotal Recommended Credits:", total_credits)

def display_remaining_courses(remaining_courses, recommended_courses, completed_courses):
    '''explain why remaining listed courses were not recommended'''
    remaining_not_recommended = []
    for course in remaining_courses:
        if course not in recommended_courses:
            remaining_not_recommended.append(course)

    if len(remaining_not_recommended) == 0:
        return

    print("\nOTHER LISTED COURSES TO COMPLETE")
    for course in remaining_not_recommended:
        print("\nCourse:", course[0], "-", course[2])
        if course[3] == ["Check for Prerequisites"]:
            print("Prerequisites are not in the data file; check the catalog.")
        elif len(build_course_bundle(course, remaining_courses, completed_courses, recommended_courses)) == 0:
            print("One or more listed prerequisites or co-requisites are not completed or available.")
        else:
            print("Not recommended this term because of the credit limit.")

def main():
    '''main program'''
    '''load course info'''
    all_courses = load_course_data()
    if len(all_courses) == 0:
        print("The course advisor cannot continue without course data.")
        return

    '''get student info and store it'''
    user_info = get_user_info()
    if user_info is None:
        return
    name, scholar, is_scholar, track_name, major = user_info

    '''get completed courses'''
    completed_courses, in_progress_courses, honors_taken, honorsRemaining = get_completed_courses(is_scholar, all_courses, track_name)
    print("In-progress courses:", in_progress_courses)

    interests = get_user_interests()
    '''get cred limit'''
    max_credits = get_max_credits(is_scholar)

    '''get remaining courses'''
    remaining_courses = find_remaining_courses(all_courses, completed_courses, in_progress_courses)

    '''recommend courses and store it'''
    recommended_courses, total_credits = recommend_courses(remaining_courses, max_credits, completed_courses)

    '''display everything yaya'''
    print("\nHello", name + "!")
    print("Major:", major)
    print("Scholar Status:", scholar)

    if scholar.lower() == "dorman":
        print("Dorman Track:", track_name)

    display_courses(recommended_courses, total_credits)
    display_remaining_courses(remaining_courses, recommended_courses, completed_courses)

    remaining_elective_credits = get_remaining_elective_credits(
        completed_courses,
        in_progress_courses + recommended_courses
    )
    remaining_term_credits = max_credits - total_credits
    elective_recommendations, elective_credits = recommend_elective_courses(
        all_courses,
        completed_courses,
        in_progress_courses,
        recommended_courses,
        interests,
        remaining_term_credits,
        remaining_elective_credits
    )
    display_courses(elective_recommendations, elective_credits, "RECOMMENDED ELECTIVES")
    honors_suggested = recommend_honors(honorsRemaining, completed_courses, in_progress_courses, recommended_courses + elective_recommendations, track_name)
    display_honors(honors_suggested, honorsRemaining)
    if track_name == 'dean' and len(honorsRemaining) == 0:
        print('\nYou have completed your Dean Scholar requirement of 3 honors courses.')
    if track_name == 'multidisciplinary' and len(honors_suggested) == 0:
        print('\nYou have completed your honors requirements for the multidisciplinary track.')
    display_elective_options(
        all_courses,
        interests,
        completed_courses,
        in_progress_courses,
        recommended_courses + elective_recommendations,
        remaining_elective_credits
    )

    all_remaining_credits = get_remaining_elective_credits(completed_courses, in_progress_courses)
    display_elective_requirements(all_remaining_credits)

    major_elective_categories = ["CS300", "TECH200", "TECH300"]
    uncompleted_major_courses = find_remaining_courses(all_courses, completed_courses, [])
    completed_elective_credits = get_remaining_elective_credits(completed_courses, [])
    major_requirements_complete = len(uncompleted_major_courses) == 0
    for category in major_elective_categories:
        if completed_elective_credits[category] > 0:
            major_requirements_complete = False

    if major_requirements_complete:
        print("\nThe CS major requirements tracked by this planner are complete.")
        print("Graduation status is based on major requirements, not a 120-credit total.")
    else:
        print("\nCS major requirements remain; review the required-course and major-elective sections above.")

    total_recommended_credits = total_credits + elective_credits
    print("\nTotal credits recommended for next semester:", total_recommended_credits)

'''run main'''
if __name__ == "__main__":
    main()
