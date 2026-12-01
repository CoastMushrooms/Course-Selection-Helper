# Course-Selection-Helper
This repository contains the files for a course selection helper that students can use to make course schedules. It specifically helps NJIT computer science majors plan their next semester based on their previous courses. This program reads a course catalog of the NJIT computer science major curriculum, asks the student what courses they have completed, and recommends courses they are eligible to take based on prerequisites, co-requisites, and a credit limit. 

Features
- Loads courses from CS Major Courses.txt
- Student Information Intake: name, scholar status (Dorman/Dean/Neither), and CS-major confirmation
- Completed and In-Progress Course Tracking: Checks previous courses, AP, and transfer credits
- Prerequisite/Co-Requisite Checking: Checks if user can take the course based on if they have taken its prerequisites or co-requisites
- Communication Requirement Handling: COM 312 or 313
- Standing Check: Checks user's standing based on credits for restricted courses
- Credit Limit Suggestion: Warns user about part-time or full-time student status, loss of Dorman/Dean Scholar eligibility, and overload tuition
- Elective and GER Tracking: Checks remaining credits per category, recommends electives based on student's interests
- Honors Tracks: Tracks number of honors courses for the Dorman Multidisciplinary Track


Prequirements
- Python 3.6
- No third-party packages
- CS Major Courses.txt in the same directory as the script

Usage
1. User Input: Name, scholar status, CS-major confirmation
2. User Input: Completed/in-progress/AP/transfer courses
3. User Input: Maximum credits
4. Output: Recommended courses
Course codes should be entered like CS 100 or MATH 111. Courses not in the data file can be entered, but you will be asked for their credits and which categories they count toward

Course Data File Format
One course per line, information separated by commas
CODE, CREDITS, COURSE NAME, [prerequisite or tag], [prerequisite or tag], ...
Syntax	                                    Meaning
CS 100	                                    A prerequisite (if after course name)
MATH 111 | MATH 110	                        Either course satisfies the prerequisite
COREQ:PHYS 111A	                            A co-requisite (taken together or already completed)
TAG:CORE	                                  Category tag
Check for Prerequisites	                    Placeholder: prerequisites not verified; the course is never auto-recommended

Supported tags
Tag	                                        Meaning
CORE	                                      Required course
CORE_COMM	                                  Communication requirement (COM 312 or COM 313)
OPTION	                                    Elective option
CS300, TECH200, TECH300	                    Major elective categories
AI_LR, AI_SYS, CYBER	                      Interest areas (also count toward major electives)
GER_HH200, GER_HH300, GER_SOCIAL, GER_HSS	  General education requirements
FREE	                                      Free elective
COOP	                                      Co-op course (3-credit cap)

Program Structure
Function 	                                  Purpose
load_course_data()                          Parses through and gets information from course file
get_user_info()                             Collects student's name/scholar/major information
get_completed_courses                       Collects courses, grades, and honors info
get_max_credits()                           Validates semester credit limit
find_remaining_courses()                    Finds unmet required courses
prerequisites_complete()                    Checks prerequisites and standing
recommend_courses()        	                Picks core courses within the credit limit
display_courses()                           Displays recommended courses
main()                                      Runs full program flow

Limitations
- Only CS majors are supported, other majors exit the program
- Only the multidisciplinary track for Dorman scholars is supported
