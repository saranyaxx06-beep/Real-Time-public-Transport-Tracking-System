🚌 Real-Time Public Transport Tracking System



Project Overview



The Real-Time Public Transport Tracking System is a web application developed using Python and Streamlit. The project is designed to help passengers track public buses in small cities and rural areas. It allows users to view bus details, current locations, and operational status. Drivers can update bus information, and the system displays the latest data in real time.



Objectives



\- To provide a simple public transport tracking solution.

\- To help passengers know the current status of buses.

\- To reduce waiting time at bus stops.

\- To demonstrate frontend and backend integration using Python and Streamlit.



Features



\- View all available buses.

\- Search buses by bus number.

\- Display route, location, and status information.

\- Driver update system for changing bus location and status.

\- Dashboard showing transport statistics.

\- Simple and user-friendly interface.



Technologies Used



Frontend



\- Streamlit



Backend



\- Python



Database



\- CSV File (buses.csv)



Libraries



\- Pandas

\- Streamlit



Project Structure



Public-Transport-Tracker/

│

├── app.py

├── buses.csv

├── requirements.txt

└── README.md



Installation



Step 1: Install Required Libraries



pip install -r requirements.txt



Step 2: Run the Application



streamlit run app.py



How the System Works



1\. Bus information is stored in the "buses.csv" file.

2\. The application reads the data using the Pandas library.

3\. Users can view and search bus information.

4\. Drivers can update the current location and status of buses.

5\. Updated data is saved back to the CSV file.

6\. The dashboard automatically displays updated statistics.



Dashboard Metrics



The system displays:



\- Total Number of Buses

\- Running Buses

\- Stopped Buses



Modules



Passenger Module



\- View available buses

\- Check bus details

\- Search buses



Driver Module



\- Update current location

\- Update bus status

\- Save changes to the system



Dashboard Module



\- Display transport statistics

\- Show current operational status



Advantages



\- Easy to use

\- Low cost implementation

\- Suitable for small cities

\- Helps passengers save time

\- Provides real-time updates

\- Simple maintenance



Future Enhancements



\- GPS-based live tracking

\- Interactive maps

\- User authentication system

\- Mobile application integration

\- Real-time notifications

\- Cloud database support



Expected Outcome



The system provides an efficient method for monitoring public transportation in small cities. Passengers can quickly access bus information, while transport operators can update vehicle status through a simple interface.



License



This project is developed for educational and academic purposes only.

