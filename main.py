''''
This program basically looks through the text file and gets the NJIT CS
courses and credit info, then compares it to the student's completed courses
to determine what they need to do. 

what needs to be added
- Course prereqs need to be checked
- Seperate gen eds and cs requirements
- Check course eligibility
- Graduation check
'''

# information about the user
isDormanScholar = False
isDeanScholar = False
scholarTrack = ""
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

# global check if choices matches allowed option
def is_valid(user_input, valid_options):
    for option in valid_options:
        if user_input.upper() == option.upper():
            return True
    return False

# load information from file
def load_course_data():
    all_courses = []
    try:
        course_file = open("CS Major Courses.txt", "r")
        lines = course_file.readlines()
        course_file.close()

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
            i = 3
            while i < len(parts):
                if parts[i] != "":
                    prerequisites_list.append(parts[i])
                i += 1
                
            all_courses.append([course_code, credits, course_name, prerequisites_list])
    
    except FileNotFoundError:
        print("Course data file not found: CS Major Courses.txt")    
    
    return all_courses

# get student info
def get_user_info():
    print("Welcome to the NJIT CS Course Advisor!")
    # info in
    name = input("Enter your name: ")
    while name=='':
        name=input('Invalid input. Please enter your name: ')
    
    scholar = input("Are you a Dorman Scholar, Dean Scholar, or Neither? ")
    # forces a decision 
    while not is_valid(scholar, ["Dorman", "Dean", "Neither"]):
        scholar = input("Invalid input. Enter Dorman, Dean, or Neither: ")

    is_scholar = False
    track = ""

    # scholar trigger for special condition
    if scholar.lower() == "dorman":
        is_scholar = True
        tracks=['multidisciplinary', 'global studies', 'medical humanities', 'leadership & civic engagement']
        track = input("Enter your Dorman track: ").strip().lower()
        while track not in tracks:
            track=input('Invalid track. The options are multidisciplinary, global studies, medical humanities, and leadership & civic engagement. Enter your Dorman track: ').strip().lower()
    elif scholar.lower() == "dean":
        is_scholar = True
    
    # eh it's restrictive rn but whatever
    major = input("This application is only for CS majors. Are you a CS major? Enter yes or no: ").lower()
    while major!='yes':
        reevaluate=input("Invalid major. This program is only for CS majors. Would you like to reconsider? Enter yes or no: ").strip().lower()
        if reevaluate=='yes':
            major=input("This program is only for CS majors. Are you a CS major? Enter yes or no: ").strip().lower()
        else: 
            print('Your major is not applicable for our program. Thank you.')
            return None
    major='CS'

    '''
    while not is_valid(major, ["CS"]):
        major = input("Invalid major. Enter CS: ").upper()
    '''

    # tuple with all this info
    return name, scholar, is_scholar, track, major

# get completed courses
def get_completed_courses(is_scholar, all_courses, track_name=None):
    completed_courses = []
    if track_name is None:
        track_name = scholarTrack
    track_name = track_name.strip().lower()

    num_completed = input("How many courses have you completed or have credit for? ").strip()
    while not num_completed.isdigit():
        num_completed=input('Invalid input. Enter an integer. How many courses have you completed or have credit for? ').strip()
    num_completed=int(num_completed)

    if is_scholar and num_completed > 0:
        honors_taken = input("How many honors courses have you taken? ")
        while not honors_taken.isdigit():
            honors_taken=input('Invalid input. Enter an integer. How many honors courses have you taken?').strip()
        honors_taken=int(honors_taken)
    else:
        honors_taken = 0

    # loop that adds them in
    for i in range(num_completed):
        courseName = input("Enter completed course code (example: CS 100) (physics example: PHYS 111 and 111A): ").strip().upper()
        confirm=input(f'You entered course {courseName} please confirm if it is correct (yes/no): ').strip().lower()
        while confirm!='yes':
            courseName = input("Re-enter completed course code (example: CS 100) (physics example: PHYS 111 and 111A): ").strip().upper()
            confirm=input(f'You entered course {courseName} please confirm if it is correct (yes/no): ').strip().lower()
        for course in all_courses:
            if courseName == course[0].upper():
                completed_courses.append(course)

    # honors track stuff
    honorsCourses=[]
    for course in range(honors_taken):
        honorsCourse=input('Please specify your completed honors course code (example: CS 100)').strip().upper()
        confirmHonors=input(f'You entered course {honorsCourse} please confirm if it is correct (yes/no): ').strip().lower()
        while confirmHonors!='yes':
            honorsCourse = input("Re-enter completed honors course code (example: CS 100)").strip().upper()
            confirmHonors=input(f'You entered course {honorsCourse} please confirm if it is correct (yes/no): ').strip().lower()
        honorsCourses.append(honorsCourse)
        
    if track_name == 'multidisciplinary':
        groupA=0
        groupB=0
        groupC=0
        groupD=0
        for course in honorsCourses:
            if course.endswith("HM"):
                course = course[:-2].rstrip()
                    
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

    # milestone & determining remaining honors requirement
    honorsRemaining={}
    '''
    if track=='medical humanities':
        milestone=input('Any approved milestone experiences: research, study abroad, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:')
    else: 
        milestone=input('Any approved milestone experiences: research, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:')
    '''
    
    honorsRemoved=0
    if is_scholar and track_name:
        if track_name=='medical humanities':
            milestone=input('Any approved milestone experiences: research, study abroad, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:').strip().lower()
        else:
            milestone=input('Any approved milestone experiences: research, service abroad (such as Engineers without Borders, GlobeMed, etc.), co-ops, and internships? yes/no:').strip().lower()
        while milestone not in ('yes', 'no'):
            milestone=input('Invalid input. Enter yes or no: ').strip().lower()

        if milestone=='yes':
            honorsRemoved=input('How many honors courses can you remove?').strip()
            while not honorsRemoved.isdigit():
                honorsRemoved=input('Invalid input. How many honors courses can you remove? ').strip()
            honorsRemoved=int(honorsRemoved)
        
    if track_name=='multidisciplinary':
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
    

    return completed_courses, honors_taken, honorsRemaining

# get max creds
def get_max_credits(is_scholar):
    keep_asking = True

    while keep_asking:
        max_credits_input = input("Maximum credits you want to take next semester: ").strip()
        while not max_credits_input.isdigit():
            max_credits_input = input("Invalid input. Enter a positive integer: ").strip()
        max_credits = int(max_credits_input)

        # part timers
        if max_credits < 12:
            if is_scholar:
                answer = input("You may lose Scholar eligibility. Reconsider? (yes/no): ")
            else:
                answer = input("You will be considered part-time. Reconsider? (yes/no): ")
            if answer.lower() == "no":
                keep_asking = False
        # overtimers
        elif max_credits > 19 or (max_credits > 17 and not is_scholar):
            answer = input("You may have to pay extra overload tuition. Reconsider? (yes/no): ").strip().lower()
            if answer.lower() == "no":
                keep_asking = False
        # normal student
        else:
            keep_asking = False

    return max_credits

# find courses uncompleted
def find_remaining_courses(all_courses, completed_courses):
    remaining_courses = []
    # checks each in list
    for course in all_courses:
        if course not in completed_courses:
            remaining_courses.append(course)

    return remaining_courses

# determine academic standing based on number of completed credits
def determine_standing(completed_courses):
    completedCredits = 0
    for course in completed_courses:
        completedCredits += course[1]
    if completedCredits <= 28:
        return "Freshman"
    elif completedCredits <= 56:
        return "Sophmore"
    elif completedCredits <= 90:
        return "Junior"
    else:
        return "Senior"

#check if prerequisites for a course are completed and have correct standing
def prerequisites_complete(checkingCourse, completed_courses):
    prerequisitesList = checkingCourse[-1]
    if prerequisitesList == ["Check for Prerequisites"]:
        return True
    for prerequisite in prerequisitesList:
        prerequisiteFound = False
        for course in completed_courses:
            if course[0].upper() == prerequisite.upper():
                prerequisiteFound = True
        if not prerequisiteFound:
            return False

    if checkingCourse[0] == "YWCC 207":
        if determine_standing(completed_courses) == "Freshman":
            return False
        
    return True

# recommend courses based on creds
def recommend_courses(remaining_courses, max_credits, completed_courses):
    recommended_courses = []
    total_credits = 0

    # add them in if fits the conditions
    for course in remaining_courses:
        if prerequisites_complete(course, completed_courses):
            course_code = course[0]
            credits = course[1]
            course_name = course[2]
            if total_credits + credits <= max_credits:
                recommended_courses.append(course)
                total_credits += credits

    return recommended_courses, total_credits

# display recommended courses
def display_courses(recommended_courses, total_credits):
    print("\nRECOMMENDED COURSES")

    if len(recommended_courses) == 0:
        print("No courses could be recommended.")
        return
    for course in recommended_courses:
        print("\nCourse:", course[0])
        print("Course Name:", course[2])
        print("Credits:", course[1])
        if course[-1] == ["Check for Prerequisites"]:
            print("Choose a course from the catalog and check for prerequisites")

    print("\nTotal Recommended Credits:", total_credits)

# main program
def main():
    # load course info
    all_courses = load_course_data()

    # get student info and store it
    user_info = get_user_info()
    if user_info is None:
        return
    name, scholar, is_scholar, track, major = user_info

    # get completed courses
    completed_courses, honors_taken, honors_remaining = get_completed_courses(is_scholar, all_courses, track)
    print("Completed courses:", completed_courses)

    # get cred limit
    max_credits = get_max_credits(is_scholar)

    # get remaining courses
    remaining_courses = find_remaining_courses(all_courses, completed_courses)

    # see if student did all the courses in the file
    if len(remaining_courses) == 0:
        print("\nCongrats", name + "! You have completed all courses in the file!")
        return

    # recommend courses and store it
    recommended_courses, total_credits = recommend_courses(remaining_courses, max_credits, completed_courses)

    # display everything yaya
    print("\nHello", name + "!")
    print("Major:", major)
    print("Scholar Status:", scholar)

    if scholar.lower() == "dorman":
        print("Dorman Track:", track)

    display_courses(recommended_courses, total_credits)

# run main
if __name__ == "__main__":
    main()
