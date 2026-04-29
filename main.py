"""
Module 7 Critical Thinking Assignment
Course Information Lookup System
Author: Gabriel (Ayefoumi Adoukonou)
Purpose: Manage course information using dictionaries with user input validation
"""

def display_welcome():
    """Display welcome message and program overview."""
    print("=" * 60)
    print("COURSE INFORMATION LOOKUP SYSTEM")
    print("=" * 60)
    print()

def initialize_data() -> tuple[dict, dict, dict]:
    """
    Initialize and return three dictionaries containing course data.

    Returns:
        Tuple of (rooms_dict, instructors_dict, times_dict)
    """
    # Dictionary: Course Number -> Room Number
    rooms = {
        "CSC101": "3004",
        "CSC102": "4501",
        "CSC103": "6755",
        "NET110": "1244",
        "COM241": "1411"
    }

    # Dictionary: Course Number -> Instructor Name
    instructors = {
        "CSC101": "Haynes",
        "CSC102": "Alvarado",
        "CSC103": "Rich",
        "NET110": "Burke",
        "COM241": "Lee"
    }

    # Dictionary: Course Number -> Meeting Time
    times = {
        "CSC101": "8:00 a.m.",
        "CSC102": "9:00 a.m.",
        "CSC103": "10:00 a.m.",
        "NET110": "11:00 a.m.",
        "COM241": "1:00 p.m."
    }

    return rooms, instructors, times

def search_courses_by_partial_number(search_term: str, valid_courses: list) -> list:
    """
    Search for courses by partial course number match.

    Args:
        search_term: Partial or full course number
        valid_courses: List of valid course numbers

    Returns:
        List of matching course numbers
    """
    search_upper = search_term.upper()
    return [course for course in valid_courses if search_upper in course]

def search_courses_by_instructor(search_term: str, instructors: dict) -> list:
    """
    Search for courses by instructor name (case-insensitive partial match).

    Args:
        search_term: Partial or full instructor name
        instructors: Dictionary of course instructors

    Returns:
        List of matching course numbers
    """
    search_lower = search_term.lower()
    return [course for course, instructor in instructors.items()
            if search_lower in instructor.lower()]

def search_courses_by_room(search_term: str, rooms: dict) -> list:
    """
    Search for courses by room number.

    Args:
        search_term: Room number
        rooms: Dictionary of course rooms

    Returns:
        List of matching course numbers
    """
    return [course for course, room in rooms.items() if search_term == room]

def display_course_info(course_num: str, rooms: dict, instructors: dict, times: dict) -> None:
    """
    Display all information for a requested course.

    Args:
        course_num: Course number (will be uppercased)
        rooms: Dictionary of course room numbers
        instructors: Dictionary of course instructors
        times: Dictionary of course meeting times
    """
    course_num = course_num.upper()
    print()
    print("-" * 60)
    print(f"COURSE INFORMATION FOR {course_num}")
    print("-" * 60)
    print(f"  Room Number:    {rooms[course_num]}")
    print(f"  Instructor:     {instructors[course_num]}")
    print(f"  Meeting Time:   {times[course_num]}")
    print("-" * 60)
    print()

def get_user_input(valid_courses: list, instructors: dict, rooms: dict) -> str:
    """
    Prompt user for search query with flexible matching.
    Supports partial course number, instructor name, or room number.

    Args:
        valid_courses: List of valid course numbers
        instructors: Dictionary of course instructors
        rooms: Dictionary of course rooms

    Returns:
        Valid course number (uppercased) or "QUIT"
    """
    while True:
        try:
            search_input = input("\nSearch by: course number, instructor name, or room number\n(or 'QUIT' to exit): ").strip()

            # Allow user to exit
            if search_input.upper() == "QUIT":
                return "QUIT"

            # Validate input is not empty
            if not search_input:
                print("Error: Please enter a search term.")
                continue

            # Try matching by partial course number
            course_matches = search_courses_by_partial_number(search_input, valid_courses)

            # Try matching by instructor name
            instructor_matches = search_courses_by_instructor(search_input, instructors)

            # Try matching by room number
            room_matches = search_courses_by_room(search_input, rooms)

            # Combine all matches (remove duplicates)
            all_matches = list(set(course_matches + instructor_matches + room_matches))
            all_matches.sort()

            if not all_matches:
                print(f"\nError: No courses found matching '{search_input}'.")
                print("Try searching by course number (e.g., CSC, NET), instructor name (e.g., Haynes),")
                print("or room number (e.g., 3004).")
                continue

            elif len(all_matches) == 1:
                # Single match found - return it directly
                return all_matches[0]

            else:
                # Multiple matches - ask user to select
                print(f"\nFound {len(all_matches)} matching course(s):")
                for i, course in enumerate(all_matches, 1):
                    print(f"  {i}. {course} - Room {rooms[course]}, Instructor {instructors[course]}")

                while True:
                    try:
                        selection = input("\nEnter item number (1-" + str(len(all_matches)) + ") or course code (or press Enter to search again): ").strip()
                        if not selection:
                            break

                        # Check if user entered a number (1, 2, 3, etc.)
                        if selection.isdigit():
                            index = int(selection) - 1
                            if 0 <= index < len(all_matches):
                                return all_matches[index]
                            else:
                                print(f"Error: Please enter a number between 1 and {len(all_matches)}.")
                        # Check if user entered a course code
                        elif selection.upper() in all_matches:
                            return selection.upper()
                        else:
                            print(f"Error: Please enter a number (1-{len(all_matches)}) or one of the course codes listed above.")
                    except Exception as e:
                        print(f"An error occurred: {e}. Please try again.")
                continue

        except Exception as e:
            print(f"An error occurred: {e}. Please try again.")
            continue

def run_lookup_session(rooms: dict, instructors: dict, times: dict) -> None:
    """
    Run the main course lookup session with user interaction loop.

    Args:
        rooms: Dictionary of course room numbers
        instructors: Dictionary of course instructors
        times: Dictionary of course meeting times
    """
    valid_courses = list(rooms.keys())

    while True:
        course = get_user_input(valid_courses, instructors, rooms)

        if course == "QUIT":
            print()
            print("=" * 60)
            print("Thank you for using the Course Information Lookup System.")
            print("=" * 60)
            break

        display_course_info(course, rooms, instructors, times)

def main():
    """Main entry point for the program."""
    display_welcome()
    rooms, instructors, times = initialize_data()
    run_lookup_session(rooms, instructors, times)

if __name__ == "__main__":
    main()