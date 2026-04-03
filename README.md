# THE POMODORO APP (CS50x Final Project)
### Video Demo: https://youtu.be/b2uBu_Q81F0
### Project description:
This project is a Pomodoro web application created as my final project for CS50X. The purpose of this application is to provide a simple, distraction-free, ad-free, productivity tool that helps users structure focused work sessions and intentional rest periods.

In the modern productivity space, many tool introduce unnecessary complexity through advertisements, paywalls, user accounts, and bloated interfaces. These elements often create friction that makes studying feel tedious or overwhelming. This project was intentionally designed to remove those barriers ad isntead focus on clarity, speed, and accountability.

The app allows users to define their own work duration, rest duration, and number of Pomodoro sessions, making it flexible while maintaining structure. The goal is not to replace discipline, but to support it with a tool that is easy to avvess and simple to use.

## Languages/Framwork & tools used
* Python / Flask - backend framework for touring and session management
* HTML - page structure and templating
* CSS - custom styling
* Bootstrap - layout and responsive UI components
* Javascript - client side timer functionality
* Flask Sessions - state persistence across routes

I chose flask because CS50X already has given me experience with the tool and it allowed me to focus on logic and flow rather than configuration overhead.

## File Structure and Functionality
### app.py
This is the core backend file and controls all routing and application logic.
* The / route (index) displays the homepage and processes user input for work minutes, rest minutes, and number of Pomodoros. These values are validated and stored in Flask sessions.
* The /work route displays the active work timer and shows the current Pomodoro numver out of the total.
* The /rest route displays the rest timer, increments the Pomodoro counter, and determines whether the user should continue to another work session or be redirected to the finished page.
* The /finished route clears all session data and displays a completion message.

Sessions are used to ensure data persists across routes and to enforce the intended Pomodoro flow. Safety checks redirect users back to the homepage if required session data is missing.

## templates/layout.html
This file defines the base HTML layout shared across all pages using Jinja templating.

It includes:
* Standard HTML document structure
* Bootstrap CSS and JavaScript via CDN
* A link to the custom stylesheet
* A {% block main %} section that child templates extend

Using a base layout ensures consistency across all pages and avoids code duplication.

## templates/index.html
This is the homepage of the application.

It introduces the Pomodoro technique and provides a form where the user can input:
* Work duration (minutes)
* Rest duration (minutes)
* Number of Pomodoro sessions

The form submits data to the backend, which initializes the Pomodoro session and redirects the user to the work phase.

## templates/work.html
This page represents the work phase of the Pomodoro cycle.

It displays:
* The current Pomodoro number
* The total number od Pomodoros
* A live countdown timer

JavaScript embedded in the page controls the timer logic. When the timer reaches zero, the user is automatically redirected to the rest phase.

## templates/rest.html
This page represents the rest phase between Pomodoro sessions.

It uses similar JavaScript logic to work.html, but redirects the user back to the work phase once the rest timer completes. During this phase, the backend increments the Pomodoro counter and checks whether the user has completed all sessions.

## templates/finished.html
This page is shown once all the Pomodoros are completed.

It displays a congratulatory message and provides a button that allows the user to return to the hompeage to start a new session.

## static/styles.css
This file contains all custom styling for the application.

Key design choices include:
* A black background to reduce visual distraction
* Centered content to keep attention focused
* Serif fonts for readability and simplicity/aesthetics
* Flexbox layout for consistent centering across devices

The styling is intentionally minimal so the interface supports focus rather than competing for attention.

## Design Decisions
### Minimalism Over Feature Creep
This project deliberately avoids features such as:
* User Authentication
* Database or long-term data storage
* Notifications or analytics

These features were excluded to keep the application focused on immediate usability and avoid unnecessary complexity.

## No Login system
A login system was intentionally left out. Requiring accounts or credentials would add friction and distract from the core purpose of the application. Users can begin a Pomodoro session immediately upon visiting the site.

## Dark User Interface
The dark interface with high-contrast text was chosen to reduce eye strain and minimize distractions, especially when the app is used alongside other programs during extended study sessions.

## Inline JavaScript for Timers
Timer logic is implemented directly withing the work.html and rest.html templates. For a project of this size, this approach keep related logic close to the UI and avoids unnecessary file seperation.

## Challenges Faced
The most challenging aspect of this project was managing state across multiple routes. Mainting timer values and Pomodoro progress required carful use of Flask sessions and redirect logic to ensire user could not bypass steps or disrupt the intended workflow.

Designing the application flow to be both flexible and controlled was an important learning experience and reinforced the importance of state managemnt in web applications.

## How to Run The Project

1. Install Python 3
2. Install Flask
```
pip install flask
```
3. (Because the Repo is Pirvate) Download the project files and navigate to the project directory
4. Run the app
```
python app.py
```
5. Open a browser and navigate to your browser:
```
Local Browser Only
```

## Acknowledgments 
This project was completeed as part of CS50X. Special thanks to the CS50 staff for creating a course that emphasizes problem-solving, discipline, and understanding. I've learned so much since the begininning and a special thanks to David J Malan for making the lectures as concise as possible. Thank you all! This was my final project for CS50X...
