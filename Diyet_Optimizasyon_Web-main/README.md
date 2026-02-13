# Diyet_Optimizasyon_Web


T.C.
İSTANBUL AREL UNIVERSITY
DEVELOPMENT OF A LINEAR PROGRAMMING BASED WEB SERVICE FOR PERSONALIZED ONCOLOGICAL NUTRITION PLANNING



Interdisciplinary Project
Doğa Ünver, Tuğçe Yıldırım, Görkem Tekin
İSTANBUL, 2025 
T.C.
İSTANBUL AREL UNIVERSITY
FACULTY OF ENGINEERING
DEPARTMENT OF INDUSTRIAL AND COMPUTER ENGINEERING
DEVELOPMENT OF A LINEAR PROGRAMMING BASED WEB SERVICE FOR PERSONALIZED ONCOLOGICAL NUTRITION PLANNING
Interdisciplinary Project
Doğa Ünver, Tuğçe Yıldırım, Görkem Tekin
Supervisor: Asst. Prof. Bülent ŞİMŞEK
İSTANBUL, November,2025

 
T.C.
İSTANBUL AREL UNIVERSITY
FACULTY OF ENGINEERING
DEPARTMENT OF INDUSTRIAL AND COMPUTER ENGINEERING
DEVELOPMENT OF A LINEAR PROGRAMMING BASED WEB SERVICE FOR PERSONALIZED ONCOLOGICAL NUTRITION PLANNING
Doğa Ünver, Tuğçe Yıldırım,Görkem Tekin
24/11/2025
Supervisor: Asst. Prof. Bülent ŞİMŞEK
We hereby state that we have held the graduation examination of Doğa Ünver, Tuğçe Yıldırım, Görkem Tekin and agree that the student has satisfied all requirements.
THE EXAMINATION COMMITTEE
Committee Member		Signature		
1.	…………………………………….		……………………………...
2.	…………………………..………...		……………………………...
3.	…………………………..………...		……………………………...
 
ABSTRACT
DEVELOPMENT OF A LINEAR PROGRAMMING BASED WEB SERVICE FOR PERSONALIZED ONCOLOGICAL NUTRITION PLANNING

Doğa Ünver, Tuğçe Yıldırım, Görkem Tekin 
Faculty of Engineering 
Department of Industrial and Computer Engineering 
When it comes to patients undergoing cancer treatment, their nutritional needs are quite different from those of healthy individuals. This is largely due to the various treatment methods they go through, like chemotherapy and radiotherapy, as well as the progression of the disease itself. These patients need a higher protein intake to aid in tissue repair, but they also need to limit their fat and sugar consumption to reduce side effects from treatment and maintain their overall health.
Right now, diet plans that strive to achieve this tricky nutritional balance—high in protein but low in fat and sugar, while also hitting specific calorie targets—are typically crafted by dietitians or through basic apps that just track calories. Unfortunately, the manual approach can be really time-consuming and is often prone to mistakes, while general apps don’t have the capability to optimize the multiple strict requirements that come with oncological nutrition. This makes it tough to meet the personalized nutritional needs of patients in a quick, accurate, and adaptable way
Key Words: Cancer treatment, health, diet plan 

 
ÖZET
SİMÜLASYON İLE ACİL TAHLİYE SÜREÇLERINDE BİNA İÇ TASARIMININ 
ETKİSİNİN ARAŞTIRILMASI

Doğa Ünver, Tuğçe Yıldırım, Görkem Tekin
Mühendislik Fakültesi
Endüstri ve Bilgisayar Mühendisliği Bölümü

Kanser tedavisi gören hastaların beslenme gereksinimleri, sağlıklı bireylerinkinden oldukça farklıdır. Bu durum büyük ölçüde, kemoterapi ve radyoterapi gibi uygulanan çeşitli tedavi yöntemlerinden ve hastalığın kendi ilerleyişinden kaynaklanmaktadır. Bu hastalar, doku onarımını desteklemek için daha yüksek protein alımına ihtiyaç duyarken; tedavinin yan etkilerini azaltmak ve genel sağlıklarını korumak adına yağ ve şeker tüketimlerini de sınırlamalıdırlar.
Günümüzde, bu hassas beslenme dengesini (yüksek protein, düşük yağ/şeker ve belirli kalori hedefleri) sağlamayı amaçlayan diyet planları, genellikle diyetisyenler tarafından veya sadece kalori takibi yapan basit uygulamalar aracılığıyla oluşturulmaktadır. Ne yazık ki manuel yaklaşım oldukça zaman alıcı ve hataya açık olabilirken, genel amaçlı uygulamalar onkolojik beslenmenin gerektirdiği çoklu ve katı kısıtları optimize etme yeteneğine sahip değildir. Bu durum, hastaların kişiselleştirilmiş beslenme ihtiyaçlarının hızlı, doğru ve uyarlanabilir bir şekilde karşılanmasını zorlaştırmaktadır.
.

Anahtar Kelimeler: Kanser tedavisi, sağlık, diyet planı 
ACKNOWLEDGEMENTS

I would like to express my sincere gratitude to my advisor, Asst. Prof. Bülent ŞİMŞEK , for his unwavering support, guidance, and encouragement throughout the course of my research. His expertise, constructive feedback, and dedication played a pivotal role in shaping this thesis.

We are also deeply thankful to the esteemed academicians who have contributed to our education and the intellectual environment at our institution. Their valuable insights and mentorship have enriched our academic journey.

Lastly, we express our heartfelt gratitude to our family and friends for their unwavering support and understanding. Their encouragement sustained us during challenging times and made this academic endeavor a truly rewarding experience.


Doğa Ünver
Tuğçe Yıldırım
Görkem Tekin
                                                                  
TABLE OF CONTENT
ABSTRACT ............................................................................................. iv
ÖZET .......................................................................................................................... v
ACKNOWLEDGEMENTS ..................................................................................... vi
LIST OF FIGURES ........................................................................ x
LIST OF ABBREVIATIONS ................................................................................ xi
1. INTRODUCTION ........................................................................................................... 1
1.1. What is Oncological Nutrition? ..................................................................................... 2
1.2. What is a Personalized Diet Plan? ............................................................................ 2 1.3. Project Preparation Stages .................................................................................... 2
1.4. Identification of Nutritional Requirements .............................................................. 2
1.4.1. Assessment of Patient Needs (Risk Assessment) ...................................................2 1.4.2. Possibility of Side Effects (Nausea, Taste Changes) .......................................... 3
1.4.3. Importance of Macro-Nutrient Balance .................................................................3 1.5. Determination of Preventive and Restrictive Measures (Constraints) ........................3
1.6. Determination of Optimization Methods .....................................................................3
1.7. Determination and Criteria of Foods to be Assigned ....................................................4
1.8. Determination of Software Methods (API & Backend) ............................................4
1.8.1 Backend Architecture…………………………………………………………………….4
1.9. Documentation and Reporting ....................................................................................5
1.10. New Diet Plan Generation Model .............................................................................5
1.11. What is Automated Diet Planning? ........................................................................5
1.12. Importance of Automated Planning ...........................................................................5
1.12.1. Protection of Patient Health ...........................................................................5
1.12.2. Reducing Calculation Errors ................................................................................5
1.12.3. Effective Time Management for Dietitians ...........................................................5
1.12.4. Service Continuity (24/7 Availability) .................................................................6 
1.12.5. Compliance with Medical Standards ....................................................................6
1.13. Optimization Concepts and Regulations .................................................................6 
1.13.1. What is an Optimal Solution? ...............................................................................6 1.13.2. Selection of Objective Function ...........................................................................6 1.13.3. Mathematical Constraints ..................................................................................6 1.13.3.1. Number and Type of Constraints ................................................................6
11.13.3.2. Hard vs Soft Constraints .............................................................................6
1.14. Software Guidance (User Interface Flow) ..............................................................6 
1.15. Conditions Affecting Diet Optimization ............................................................6 
1.15.1. Patient's Caloric Needs .......................................................................................6
1.15.2. Protein Requirements .........................................................................................6 
1.15.3. Fat and Sugar Limitations .................................................................................7 
1.16. Calculation of Nutritional Values .........................................................................7 
1.16.1. Food Database Information ................................................................................7  1.16.2. Calculation of Total Calories .............................................................................7
1.16.3. Determination of Processing Speed (Latency) ....................................................7 
2. LITERATURE REVIEW ............................................................................................8 
2.1. Mathematical Modeling in Nutrition (LP) ................................... 8
2.2. Web-Based Decision Support Systems ...................................................................8
3. METHODOLOGY .......................................................................................................9 
3.1. The Importance of Linear Programming in Diet Plans .............................................10 
3.2. Types of Software Tools and Their Features (Python, Flask, PuLP) ........................10 
3.3. Collecting Data (Distributed System Architecture) .................................................10 
3.3.1. Client Layer (Data Input) .....................................................................................10  3.3.2. Server Layer (API Processing) ..............................................................................10  3.3.3. Database Layer (Storage) .....................................................................................11 
4. REFERENCES ............................................................................................................11
4.References......................................................................................................................12



LIST OF FIGURES
Figure 1: ----
 
LIST OF ABBREVIATIONS
API:             Application Programming Interface

LAN:               Local Area Network

LP:               Linear Programming

MILP:                Mixed-Integer Linear Programming

REST:               Representational State Transfer

DCR:                  Daily Calorie Requirement

PuLP:  A python library for linear optimization

   	 
1.	INTRODUCTION
Oncological diseases significantly alter the metabolic and nutritional needs of patients, often leading to severe weight loss, muscle wasting, and treatment-related complications. Chemotherapy, radiotherapy, and immunotherapy can induce side effects such as nausea, loss of appetite, mucositis, and taste alterations, making it difficult for patients to maintain adequate nutritional intake. Proper nutrition plays a decisive role in improving treatment tolerance, supporting immune function, and enhancing overall quality of life. For these reasons, personalized and precisely calculated diet plans have become a critical component of oncological care.

However, traditional diet planning relies heavily on manual calculations by dietitians, a process that is both time-consuming and prone to human error. Balancing macronutrients under strict medical constraints—such as high protein needs and strict limits on sugar and fat—requires working with multi-dimensional nutritional data that becomes increasingly difficult to optimize without computational tools. This complexity creates a need for automated and mathematically sound systems that can assist healthcare professionals in generating safe, efficient, and individualized diet plans. (Baldwin & Weekes, 2011)
  






 1.1Aim of the Study
The primary aim of this study is to design and implement a Linear Programming model that generates optimal daily diet plans for oncology patients. The model mathematically determines the combination and quantities of food items that maximize protein intake while adhering to calorie, carbohydrate, fat, and sugar limitations.
To make the model clinically and technologically practical, it is integrated into a web-based system through a RESTful backend. This makes the optimization engine accessible to dietitians, patients, and hospital systems.

1.2What is Oncological Nutrition?
Oncological nutrition refers to the specialized dietary planning required for patients diagnosed with cancer. Unlike general nutrition, it focuses on managing the side effects of treatment (such as chemotherapy and radiotherapy), preventing malnutrition, and supporting the body's immune system. The primary goal is often to maintain body weight and muscle mass, which requires a delicate balance of high protein and controlled energy intake.( 2017 ESPEN Guidelines)

1.3What Is a Personalized Diet Plan?
A personalized diet plan is a nutrition schedule tailored to an individual's specific physiological needs, medical condition, and food preferences. In the context of this project, it involves calculating the exact amount of macro-nutrients (protein, fat, carbohydrates) a cancer patient needs based on their treatment stage and generating a daily food list that meets these requirements without exceeding safety limits for sugar and fat.
How can Linear Programming be used to generate medically safe and nutritionally optimal diet plans for oncology patients?
Linear Programming (LP) can be used by modeling the diet planning task as an optimization problem in which:
 Decision variables represent the quantity of each food item (e.g., grams or portions of item i).
The objective function is chosen to reflect the main clinical goal in this study.
 
 so the model maximizes total daily protein intake.
 Constraints enforce medical safety and nutritional feasibility, such as:
Total daily energy must be within a target range,
 

•	Sugar and fat must not exceed upper limits,
•	Portion and food-type limits.
By solving this LP with PuLP, the system automatically selects the best possible combination of foods that:
•	strictly respects all medical limits, and
•	achieves the highest possible protein intake within those limits.
Thus, LP transforms complex oncological nutrition rules into a mathematically guaranteed optimal and safe diet plan, instead of a trial-and-error or template-based approach.
Which nutritional constraints should be included as hard limits to ensure compliance with oncological guidelines?
In the proposed model, hard constraints are those that must never be violated, because they are directly related to patient safety and treatment tolerance. Typical hard constraints include:
•	Total Energy (Calorie) Limits
Daily energy within a clinically defined range (e.g., to maintain weight or prevent catabolism).
•	Minimum Protein Requirement
At least a specified amount of protein (e.g., based on g/kg/day) to support tissue repair, immune function, and treatment tolerance.
•	Maximum Sugar Limit
Upper bound on total sugar to reduce metabolic stress, avoid hyperglycemia and inflammation, and support better treatment outcomes.

•	Maximum Fat Limit
Upper bound on total fat (or even on saturated fat) to improve digestibility and reduce gastrointestinal side effects.
•	Upper Limits on Carbohydrates 
To avoid excessive carbohydrate load in patients with insulin resistance or steroid-induced hyperglycemia.
•	Portion and Food-Type Constraints
For example: no raw food for neutropenic patients, limits on certain foods per day, or exclusion of items incompatible with the patient’s condition or culture.
All these are modeled as linear inequalities (≤, ≥, =) so that any solution that violates them is infeasible and automatically rejected by the solver. This is what makes the plan “medically safe”.

Can a web-based API successfully integrate patient input with an LP optimization engine to produce real-time diet plans?
A web-based API architecture can effectively integrate patient-specific nutritional data with a Linear Programming optimization engine to generate real-time, clinically safe diet plans. In this system, the client interface serves as the data entry layer, allowing the dietitian or patient to input essential parameters such as age, weight, diagnosis, treatment status, daily calorie target, required protein level, and upper limits for sugar and fat. This information is transmitted to the server through a Flask-based Web API, which receives the data in JSON format via endpoints such as POST /api/save_user_data and POST /api/optimize_diet. The API validates the inputs and stores patient constraints in the database. The optimization engine, implemented using PuLP, then retrieves both the static nutritional dataset (from the foods table sourced from TURKOMP) and the dynamic user constraints. Based on this information, the engine constructs and solves a Linear Programming model to determine the optimal quantities of each food item. The API subsequently returns a structured JSON response containing the selected foods, portion sizes, total caloric value, macronutrient distribution, and confirmation that all constraints have been satisfied. Finally, the client interface converts this output into an interpretable daily diet plan for the user. Owing to the computational efficiency of PuLP and the lightweight nature of Flask, the system is capable of generating these optimized diet plans within milliseconds, thereby demonstrating that a web-based API can successfully support real-time, personalized nutritional planning.
Client → API → PuLP → API → Client
1.4Project Preparation Stages
The preparation of this automated diet planning system involved three main stages:
1.	Requirement Analysis: Identifying the specific nutritional constraints of cancer patients (High Protein, Low Sugar).
2.	Model Development: Formulating the mathematical problem using Linear Programming to optimize food selection.
3.	Software Implementation: Building a RESTful API with Python Flask to make the model accessible to users.

1.5	 Identification Of Nutritional Requirements
1.5.1Assessment of Patient Needs
Similar to risk assessment in emergency plans, nutritional planning requires assessing the "risk" of malnutrition or adverse reactions. Patients are evaluated based on their daily calorie expenditure, current weight, and treatment type to determine their baseline needs.

1.5.2	Possibility Of Side Effects
Cancer treatments can cause side effects like nausea, loss of appetite, or taste changes. The diet plan must account for these by selecting appropriate food textures and flavors, which acts as a constraint in our mathematical model

1.5.3Importance of Macro-Nutrient Balance
Achieving the right balance is critical. This project specifically focuses on maximizing protein for tissue repair while minimizing sugar to reduce inflammation risks, treating these as the core variables of the optimization problem.

1.1.	Determination Of Preventive And Restrictive Measures
In Linear Programming, constraints define the boundaries of a feasible solution. For this project, the preventive measures correspond to the "Hard Constraints" of the model:
•	Maximum Sugar Limit: To prevent metabolic stress.
•	Maximum Fat Limit: To ensure heart health and digestibility.
•	Minimum Protein Limit: To ensure the primary medical goal is met.


1.2.	Determination Of Optimization Methods
To solve the complex problem of selecting the best combination of foods from thousands of possibilities, Linear Programming (LP) was chosen. LP is a mathematical method used to determine the best possible outcome (such as maximum protein) in a mathematical model whose requirements are represented by linear relationships. The Simplex Algorithm, provided by the PuLP library in Python, is used as the solver engine.




1.3.	Determination And Criteria Of Foods To Be Assigned
The system uses a curated database of foods (sourced from TURKOMP). The criteria for a food item to be assigned to a diet list include its nutritional density, digestibility, and compliance with the patient's specific restrictions (e.g., no raw foods for neutropenic patients).
 
(An example of dataset on Excel)

1.8 Determination Of Software Methods (API&Backend)
This section describes the software architecture, API design and implementation, data flow, and operational considerations for integrating the Linear Programming engine (PuLP) into a robust backend service suitable for clinical use and research. The aim is to provide a secure, auditable, and low-latency service that transforms patient-specific constraints into safe, optimized daily diet plans.

1.8.1 Backend Architecture
The system follows a simple client–server architecture:
•	Client (Web Interface): Collects patient data and sends it to the server.
•	API Layer (Flask): Acts as the communication bridge; receives requests, validates data, and sends it to the optimization module.
•	Optimization Layer (PuLP): Builds and solves the Linear Programming model based on the user’s nutritional constraints.
•	Database (SQLite): Stores patient constraints, food data, previously generated diet plans.
1.9 Documentation and Reporting
Documentation and reporting play a vital role in the web-based diet planning system developed within the scope of this project. To ensure the reliability and traceability of the system, calculated nutritional requirements (protein, carbohydrates, fat, etc.), patient-specific constraints (e.g., maximum 30g sugar), and the diet lists generated by the algorithm are securely stored in the database. The system provides detailed reports accessible to both dietitians and patients. These reports include analyses showing the patient's daily caloric intake, macronutrient distribution, and the degree of compliance with the determined medical constraints.

1.10. New Diet Plan Generation Model
In this study, contrary to traditional template-based diet lists, a novel diet plan generation approach based on a Single-Objective Linear Programming model is proposed. Instead of offering static lists, this model dynamically calculates the optimal food combination according to the patient's real-time data. The model treats health limits critical for cancer patients (e.g., low fat or sugar tolerance) as "hard constraints." Thus, it is guaranteed that the generated diet plan is not only nutritionally balanced but also medically safe.
1.11. What is Automated Diet Planning?
Automated diet planning is the process of creating personalized nutrition programs using computational algorithms instead of manual calculations. In this system; the patient's weight, diagnosis, treatment status, and specific restrictions are entered into a web-based interface. The mathematical optimization engine (PuLP) running in the background processes this data to generate a scientifically grounded, error-free meal plan in seconds. This process eliminates the necessity of manually tracking calories and macronutrients.
1.12. Importance of Automated Planning
Automated planning is of great importance in oncological care due to the complexity and variability of patients' needs.
1.12.1. Protection of Patient Health: By strictly enforcing mathematical constraints, the system prevents patients from exceeding critical limits (e.g., excessive fat or sugar intake). This contributes to the management of treatment side effects and the reduction of malnutrition risk.
1.12.2. Reducing Calculation Errors: Manual diet planning is prone to human error, especially when balancing multiple nutritional elements. The automated system eliminates these errors, offering precise nutritional values.
1.12.3. Effective Time Management for Dietitians: Instead of wasting time with complex mathematical calculations, dietitians can dedicate this time to patient care, education, and psychological support.
1.12.4. Service Continuity (24/7 Availability): Thanks to the web-based structure, patients can access or update their diet plans at any moment, providing a continuous support mechanism.
1.12.5. Compliance with Medical Standards: The system is programmed in accordance with current oncological nutrition guidelines, ensuring a standardized and high-quality care process.
1.13. Optimization Concepts and Regulations
This section explains the mathematical principles and rules that form the foundation of the system.
1.13.1. What is an Optimal Solution? In this context, an optimal solution is a diet list that maximizes the objective function (e.g., protein intake) while satisfying all defined constraints (calorie limits, fat/sugar boundaries, etc.). This list represents the mathematically best food combination for the patient's current condition.
1.13.2. Selection of Objective Function: The primary objective of the model has been determined as Maximizing Protein Intake ($Z_{max} = \sum (X_i \cdot \text{Protein}_i)$). Tissue repair and immune system support are of critical importance for cancer patients.
1.13.3. Mathematical Constraints: Constraints are the rules that the model must oblige.
1.13.3.1. Number and Type of Constraints: The model includes various constraints such as Energy Balance, Macronutrient Limits (Fat, Sugar, Carbohydrate), and Portion Control.
1.13.3.2. Hard vs Soft Constraints: The system uses Hard Constraints for limits concerning patient safety (e.g., "Sugar must be less than 30g"). The model does not accept any solution that violates these rules as valid.
1.14. Software Guidance (User Interface Flow)
The user interface guides the dietitian or patient through a simple and clear workflow:
Data Entry: Patient data (age, weight, diagnosis, special restrictions) is entered into the system.
Processing: The system transmits this data to the server via the Flask API.
Output: The API returns a structured JSON diet list, which is displayed on the screen as a user-friendly daily meal plan.
1.15. Conditions Affecting Diet Optimization
There are various factors affecting the optimization process and the resulting diet plan.
1.15.1. Patient's Caloric Needs: Total daily energy requirement is the fundamental constraint. The system targets weight maintenance by calculating this need based on the patient's Basal Metabolic Rate (BMR) and activity level.
1.15.2. Protein Requirements: Due to the catabolic nature of cancer disease, high protein intake is prioritized. The model aims to meet or exceed the minimum protein threshold determined for the patient.
1.15.3. Fat and Sugar Limitations: Fat and sugar limits are critical for managing side effects such as nausea or inflammation. The system dynamically adjusts the allowable limits according to the patient's treatment status.
1.16. Calculation of Nutritional Values
The accuracy of the diet plan depends on the precision of the data and calculations used.
1.16.1. Food Database Information: The system utilizes a standardized database (sourced from TURKOMP) containing detailed nutritional data (protein, fat, carbohydrate, calories) for a wide range of foods.
1.16.2. Calculation of Total Calories: The optimization engine sums the caloric values of all selected foods ($\sum (X_i \cdot \text{Calorie}_i)$) to ensure the total remains within the patient's target range.
1.16.3. Determination of Processing Speed (Latency): The system is designed for low latency. Using a lightweight Linear Programming solver (PuLP) and a fast web framework (Flask), diet plans are generated and presented in under 200 milliseconds.
 
2.	LITERATURE REVIEW
Personalized nutrition planning plays a critical role in disease management. The literature reveals a spectrum of approaches ranging from classical mathematical models to web-based decision support systems.

Sklan and Dariel (1993) presented a Mixed-Integer Linear Programming (MILP) model for human diet planning, minimizing cost while meeting nutritional requirements. Their work highlighted the efficiency of computer-aided models over iterative manual processes. Kaçmaz, Şengül, and Eren (2018) applied Fuzzy Goal Programming for hospital menus (diabetes, liver patients) to handle uncertain data. However, their work indicated a gap in models specifically tailored for the dynamic constraints of cancer patients.

Arslan and Uçar (2020) developed a personalized meal recommendation system using clustering-based machine learning techniques. Their study demonstrates the increasing use of data-driven algorithms in nutrition planning; however, the model is not designed to manage strict medical constraints. Since clustering-based methods do not guarantee optimal nutrient balance, they are insufficient for oncological nutrition, where protein must be maximized and sugar and fat must be tightly controlled.
This highlights the necessity of deterministic optimization methods such as Linear Programming for clinical applications.


Jadayil, Rehmani, and Al-Shawabkeh (2012) developed a nutrition planning model tailored for elderly hospital patients, demonstrating how constraint-based computational methods can improve the precision and consistency of clinical diet plans. Their study highlights the importance of structured, data-driven decision-making in hospital nutrition services. However, while their model accounts for patient-specific dietary restrictions, it does not incorporate optimization techniques capable of handling complex macronutrient objectives or strict medical boundaries, such as maximum sugar or fat limits. This limitation underscores the need for more advanced optimization frameworks—such as Linear Programming—when planning diets for oncology patients, whose nutritional requirements are often more restrictive and clinically sensitive.


Stigler (1945) conducted one of the earliest formal analyses of diet optimization by attempting to determine the lowest-cost diet that meets essential nutritional requirements. Although his model was solved heuristically due to computational limitations at the time, his work laid the conceptual foundation for what later became the classical “diet problem” in Linear Programming. Stigler’s formulation demonstrated that large-scale nutritional planning could be expressed as a structured mathematical problem, setting the stage for Dantzig’s later development of the Simplex Method. The historical relevance of Stigler’s study reinforces the theoretical basis for using Linear Programming in modern diet optimization systems, including those designed for oncology patients.

Sklan and Dariel (1993) introduced a Mixed-Integer Linear Programming (MILP) model for human diet planning, demonstrating that mathematical optimization can produce nutritionally balanced and cost-effective dietary solutions more efficiently than manual methods. Their model incorporates discrete portion sizes and nutrient constraints, illustrating how optimization techniques can align dietary requirements with real-world portion structures. Although their focus was not oncology-specific, their work remains a foundational example of how mathematical programming can be applied to nutrition planning. This study directly supports the use of LP-based approaches in the current project by validating the effectiveness of optimization in developing precise and constraint-compliant diet plans.

Goyal and Kumar (2016) examined mobile diet-planning applications and demonstrated that most existing tools focus primarily on basic calorie tracking rather than comprehensive nutritional optimization. Their findings highlight that such applications lack the computational capability to evaluate multiple nutritional parameters simultaneously, making them insufficient for clinical contexts where strict macronutrient limits must be enforced. In the case of oncology patients, diet planning requires precise control of protein, sugar, and fat levels, which cannot be achieved through simple rule-based or calorie-counting applications. The limitations identified by Goyal and Kumar therefore underline the necessity of advanced mathematical optimization techniques—such as Linear Programming—to generate medically safe and nutritionally accurate diet plans tailored to patient-specific needs.





Linear Programming (LP) used in this study is grounded in the theoretical foundations established by Dantzig (1951), who formally introduced LP as a framework for obtaining optimal solutions under linear constraints. Dantzig’s work demonstrated that complex allocation problems—such as finding the best combination of nutrients while respecting strict medical limits—can be solved efficiently through the Simplex Method. The methodology applied in this project directly reflects these principles: the diet optimization model maximizes total protein intake while enforcing linear constraints that represent calorie balance, fat limits, sugar limits, and other medically critical thresholds. Thus, the mathematical structure of the diet optimization engine is built upon the classical LP theory developed by Dantzig, forming the scientific basis for generating safe and optimal nutrition plans for oncology patients.

Heinonen and Juuso (2022) explored Genetic Algorithms (GA) for personalized nutrition to minimize the distance to ideal nutrient levels. While GA offers flexibility, it does not guarantee the global optimum required for strict medical diets compared to Linear Programming.

Mohemad et al. (2018) developed "eDietForYou," a web-based decision support system using a three-tier architecture. While it successfully manages user profiles and calorie tracking, it relies on rule-based logic rather than a mathematical solver engine.

Contribution of This Project: This project fills the identified gaps by applying Linear Programming specifically to oncological nutrition constraints and exposing this optimization model through a RESTful API architecture, transforming an isolated academic model into an integratable digital health service.
 
3.	METHODOLOGY
3.1 Development Environment And Tools
Python 3.x was adopted as the core programming language. Key components include:
•	Optimization Engine: PuLP (Python-based Linear Programming library).
•	Backend & API: Python Flask (Lightweight Web Service framework).
•	Data Storage: SQLite (Structured local database).
•	Frontend & Communication: HTML, CSS, JavaScript (Client-side interface).
•	Version Control: Git/GitHub.
 3.2. Mathematical Model Formulation
In line with strict clinical nutrition standards, the model is constructed using a Single-Objective Linear Programming approach to ensure absolute compliance with maximum tolerance limits.
Objective Function: The primary goal is to maximize daily protein intake to support tissue repair:
  
(Where xi represents the amount of food item i.)
Constraints: To manage multi-dimensional nutritional needs, Carbohydrate, Fat, and Sugar are defined as hard constraints rather than weighted penalties. This ensures patient safety limits are never exceeded.





Macro Nutrient Upper Limits: 
 


Energy Balance:
 


3.3. Backend Architecture and Data Management
The backend is built on a RESTful API architecture bridging the data entry interface and the Optimization Engine.
3.3.1. Technology Selection and Infrastructure
•	Web Server Framework (Python Flask): Selected for its simplicity, rapid prototyping capabilities, and seamless integration with the Python-based PuLP library.
•	Database (SQLite): Used as a local storage solution for rapid setup and testing.
3.3.2. Database Design and Data Integration
Two main tables govern system operations:
1.	foods: Contains static data used by the optimization model (food_id, name, calorie, protein, fat, carb). Data was sourced and cleaned from the TURKOMP database.
2.	user_targets: Stores dynamic data collected from clients (user_id, target_calorie, target_protein_ratio, timestamp).

3.3.3. API Endpoints and Functions
The backend provides two core HTTP POST endpoints:
•	Data Collection Endpoint (POST /api/save_user_data): Receives user constraints in JSON format from distributed clients, validates the data, and stores it. Returns a success status.
•	Optimization Engine Endpoint (POST /api/optimize_diet): Reads current parameters, triggers the PuLP engine, processes static food data against dynamic constraints, and returns the calculated optimal diet list as a JSON object.
3.3.4. Model Integration and Deployment
The PuLP optimization code is embedded directly into the /api/optimize_diet function. The server is deployed using app.run(host='0.0.0.0', port=5000) to ensure accessibility across the Local Area Network (LAN)

4.REFERENCES
1.	Arends, J., Bachmann, P., Baracos, V., Barthelemy, N., Bertz, H., Bozzetti, F., ... & ESPEN. (2017). ESPEN guidelines on nutrition in cancer patients. Clinical Nutrition, 36(1), 11–48.
2.	Arslan, M., & Uçar, E. (2020). Personalized meal recommendation system using clustering-based techniques. International Journal of Advanced Computer Science, 11(5), 112–121.
3.	BALDWİN, C., & WEEKES, C. E. (2011). DİETARY COUNSELLİNG FOR İLLNESS-RELATED MALNUTRİTİON İN ADULTS. COCHRANE DATABASE OF SYSTEMATİC REVİEWS, (2), 1–52.
4.	DANTZİG, G. B. (1951). LİNEAR PROGRAMMİNG AND EXTENSİONS. PRİNCETON UNİVERSİTY PRESS.
5.	GOYAL, P., & KUMAR, D. (2016). A MOBİLE APPLİCATİON-BASED DİET PLANNER. INTERNATİONAL JOURNAL OF COMPUTER APPLİCATİONS, 143(3), 20–25.
6.	HEİNONEN, J., & JUUSO, E. (2022). GENETİC ALGORİTHM-BASED PERSONALİZED NUTRİENT OPTİMİZATİON. JOURNAL OF COMPUTATİONAL HEALTH SCİENCES, 4(2), 45–56.
7.	JADAYİL, W., REHMANİ, R., & AL-SHAWABKEH, A. (2012). A NUTRİTİON PLANNİNG MODEL FOR ELDERLY PATİENTS İN HOSPİTALS. JOURNAL OF CLİNİCAL NUTRİTİON MANAGEMENT, 29(2), 77–84.
8.	KAÇMAZ, A., ŞENGÜL, S., & EREN, T. (2018). MENU PLANNİNG FOR SPECİAL PATİENT GROUPS USİNG FUZZY GOAL PROGRAMMİNG. JOURNAL OF FOOD SCİENCE AND ENGİNEERİNG, 8(3), 101–111.
9.	MOHEMAD, R., FUDZEE, M. F. M., & ALİAS, R. (2018). EDİETFORYOU: A WEB-BASED PERSONALİZED DİET RECOMMENDATİON SYSTEM. JOURNAL OF INFORMATİON SYSTEMS RESEARCH, 10(1), 44–56.
10.	RAVASCO, P. (2019). NUTRİTİON İN CANCER PATİENTS. JOURNAL OF CLİNİCAL MEDİCİNE, 8(8), 1211–1224.
11.	SKLAN, D., & DARİEL, I. (1993). MİXED-İNTEGER PROGRAMMİNG FOR HUMAN DİET PLANNİNG. BRİTİSH JOURNAL OF NUTRİTİON, 70(1), 27–35.
12.	STİGLER, G. J. (1945). THE COST OF SUBSİSTENCE. JOURNAL OF FARM ECONOMİCS, 27(2), 303–31


