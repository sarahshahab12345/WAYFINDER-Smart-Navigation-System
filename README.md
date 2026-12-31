WAYFINDER
SMART NAVIGATION SYSTEM
HUMAN COMPUTER INTERACTION (HCI)
PROJECT REPORT
Academic Year: 2026


Contents
1. Introduction
2. Objectives of WAYFINDER
3. Problem Statement
4. Project Features
5. Tools and Technologies Used
6. System Flowchart
7. Working and Implementation
8. Screenshots of the Application
9. Conclusion
Note: Replace the blank cover-page details and insert your actual application screenshots and the generated system flowchart in the marked spaces before submission.
1. Introduction
WAYFINDER is a desktop-based smart navigation application developed as a Human Computer Interaction (HCI) project. It is designed to help users search for locations, find routes, view estimated travel distance and time, and explore useful places around a selected area. The application provides a simple graphical user interface so that users can access its main functions without needing advanced technical knowledge.
The system uses location and routing services from OpenStreetMap-based tools. Users can enter a starting point and a destination, view the calculated route on an interactive map, and search for nearby places such as hospitals, restaurants, petrol pumps, ATMs, and pharmacies. WAYFINDER also includes favourite locations, recent search history, and quick destination shortcuts.
The main focus of this project is to provide a clear, consistent, and user-friendly interface while making common navigation tasks easier.
2. Objectives of WAYFINDER
To develop a simple and user-friendly navigation application.
To allow users to search for a starting location and a destination.
To calculate a route and show the estimated distance and travel time.
To display the route on an interactive map.
To help users find nearby useful places based on selected categories.
To allow users to save and manage favourite locations.
To maintain a list of recent searches for quick access.
To provide Home and University shortcuts for frequently used destinations.
To improve usability through clear navigation and feedback messages.
3. Problem Statement
People often need to find routes, estimate travel time, and locate nearby services while travelling. Searching for this information through separate tools can take extra time and may be confusing, especially for users who are not familiar with navigation applications. Users may also need to enter the same frequently used locations repeatedly.
The problem addressed by WAYFINDER is the need for a single, easy-to-use interface that brings basic navigation tasks together. The application provides location search, route calculation, nearby-place search, saved favourites, recent searches, and quick destination shortcuts in one desktop application.
4. Project Features
Feature	Description
Welcome Screen	Displays the project name and a Get Started button when the application opens.
Home Dashboard	Provides access to the main navigation features through a clear dashboard and sidebar.
Location Search	Allows users to enter a starting location and a destination.
Route Finder	Calculates a driving route between the selected locations.
Distance and Estimated Time	Displays the approximate route distance and travel duration.
Interactive Map	Opens a map showing the calculated route.
Nearby Places Finder	Searches for places such as hospitals, restaurants, petrol pumps, ATMs, and pharmacies.
Favourite Locations	Allows users to save, view, and remove favourite places.
Search History	Keeps a record of recent searches so users can access them again.
Home Shortcut	Fills the destination field with the user's saved home address.
University Shortcut	Fills the destination field with KASBIT Gulshan Campus, Karachi.
User Feedback	Shows status messages and error messages to guide users when using the application.
5. Tools and Technologies Used
Technology	Purpose
Python	Main programming language used to develop the application.
Tkinter	Used to create the graphical user interface, windows, buttons, labels, input fields, and menus.
Requests	Used to send HTTP requests to location and routing services.
OpenStreetMap Nominatim	Used for searching and converting place names into geographic coordinates.
OSRM (Open Source Routing Machine)	Used to calculate routes and provide route distance and estimated duration.
SQLite / Local Database	Used by the database module to store application information such as favourites and search history, depending on the implemented database configuration.
Visual Studio Code / Python IDLE	Development environment used to write and run the Python files.
6. System Flowchart
The flowchart represents the main working process of WAYFINDER. The user launches the application, views the welcome screen, and opens the dashboard. From the dashboard, the user can select route finding, nearby-place search, favourites, search history, or quick destinations. The application processes the selected action and displays the result or an appropriate message. The user can return to the dashboard or exit the application.

7. Working and Implementation
7.1 Application Startup
When the user runs the main Python file, the WAYFINDER window opens and displays the welcome screen. The user selects Get Started to open the main dashboard.
7.2 Finding a Route
The user enters a starting location and a destination, then selects Find Route. The application uses the Nominatim service to search for the locations and obtain their coordinates. These coordinates are sent to the OSRM routing service. If a route is available, the application displays the distance and estimated travel time. The user can then open the interactive map to view the route. If a location or route cannot be found, the application displays an error or status message.
7.3 Finding Nearby Places
The user selects a nearby-place category, such as a hospital, restaurant, petrol pump, ATM, or pharmacy. WAYFINDER searches for matching places around the selected location and displays the available results.
7.4 Favourites and Search History
Users can save useful locations as favourites and access them later. The Search History section provides access to recent searches. Users can manage saved entries through the available controls.
7.5 Quick Destinations
The Home shortcut fills the destination field with the user's saved home address. If a home address has not been saved, the application asks the user to enter one. The University shortcut fills the destination field with KASBIT Gulshan Campus, Karachi.
8. Screenshots of the Application
Insert clear screenshots of the actual running application in this section. Each screenshot should show the relevant screen or feature. Suggested screenshots are listed below.

Figure 1: Welcome Screen

Figure 2: Home Dashboard

Figure 3: Route Search with Starting Location and Destination

Figure 4: Route Result Showing Distance and Estimated Time

Figure 5: Interactive Map Showing the Route

Figure 6: Nearby Places Search Results

Figure 7: Favourite Locations Screen

Figure 8: Search History Screen

Figure 9: Home and University Shortcuts
9. Conclusion
WAYFINDER is a smart navigation application developed to make basic navigation tasks easier through a simple graphical user interface. It combines location search, route calculation, distance and time estimation, interactive maps, nearby-place search, favourite locations, search history, and quick destination shortcuts. The application also provides feedback messages to improve the user experience.
This project helped demonstrate important Human Computer Interaction concepts, including user-friendly interface design, consistency, clear feedback, accessibility of common actions, and easy navigation between screens. In the future, the application could be improved by adding more accurate location suggestions, additional map features, and further customization options.
