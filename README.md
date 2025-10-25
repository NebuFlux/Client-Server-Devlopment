# Client-Server-Development
In this course at Southern New Hampshire University, I worked to create a Model View Controller software architectural pattern for a dashboard. I utilized [Dash Plotly](https://dash.plotly.com/) for the client-facing code. I developed this using a Jupyter Notebook within a Codio environment. You can view my created notebook [here](ProjectTwoDashboard.ipynb). The controller is a custom [Python CRUD Module](CRUD_Python_Module.py). These two pieces work together to pull data from a MongoDB database hosted inside the same Codio environment. As part of the assignment, I created a mock [README](ProjectTwo_README.pdf) file for the project from the perspective of a lead developer employed by Global Rain, a software engineering company. This README file extensively covers the project's tools, logic, and interface. 

---

### Coding Best Practices
To create maintainable, readable, adaptable code, I used modular object-oriented programming principles in my CRUD module. Clear docstrings, type hints, error handling, and single-responsibility methods are utilized in the class structure to establish best practices. I separated the CRUD logic from the dashboard UI in Project Two with the reusable CRUD Module. This promoted easy testing, updates, and integration for the final project. These practices can be applied to API backend developments, ETL pipelines, and other dashboards in the future.

---

### My Approach to Problems
I approach problems dynamically, evolving and adapting as my understanding of requirements grows and/or requirements and conditions change. Specifically, for this project, I started by familiarizing myself with MongoDB and the structure of NoSQL databases. Through a thorough documentation study, I understood the advantages of NoSQL databases and the intricacies of their searches and aggregation pipelines. As the requirements for the dashboard became clearer, I began to dive into the documentation for Dash Plotly and refine the CRUD module to meet requirements. I ensured the functionality of all elements in the project through extensive edge case user testing. This project allowed more freedom in the implementation of client features than others. This resulted in more research on data aggregation methods and useful interactive filters. Even though api response times were not a part of the requirements for this project, I wanted to create something that was practical in a production dashboard. This led me to implement backend paging for the dashboard and limited data fetching through the CRUD module. Ultimately, I was able to design a responsive and interactive dashboard by staying flexible in my approach and handling unforeseen errors as they were revealed. 

---

### Computer Scientists
A computer Scientist designs efficient systems solving real-world problems like data management. This project helps Grazioso Salvare filter rescue candidates efficiently with the interactive dashboard. Ultimately, the dashboard improves training selection and operational efficiency for the company by eliminating time spent manually researching candidates.
