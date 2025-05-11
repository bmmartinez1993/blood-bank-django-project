# blood-bank-app
 
## About project: Problem we solve
1. Admins can add the blood to the bank of the clinic. Clinic is location in some region.
2. Admins can see the statistics by the region and by the clinic, what kind of blood they have in some location. 
3. Simple users can search/filter/sort by location and blood type.

## Logic
1. Location: region -> clinic
   * One Region can contain many Clinics.
   * One Clinic belongs to exactly one Region.
   * Region ERD
     * Name
   * Clinic ERD
     * Name
     * Address (ln, ld)
     * Type
     * Contact details
     * Region FK
2. Blood
   * The same Blood type can be available in multiple Clinics.
   * A single Clinic can store multiple Blood types.
   * It will be many-to-many relationship and we will use 3rd table named ClinicBlood with clinic_id, blood_id, and quantity. 
   * Blood ERM
     * Type (A+, ...)
   * ClinicBlood ERM
     * Clinic FK (maybe we add region, so that it is easier to filter - faster!)
     * Blood FK
     * Quantity
   * Code
   ```
   Find all blood types in a clinic
   <clinic_object>.clinic_blood.all()

   Find all clinics storing a specific blood type:
   <blood_object>.clinic_blood.all()
   ```
3. Later we can add donors, and patients. 
   Donors are the people who will leave the request to submit their blood. 
   Patients are people who leave the request to receive the blood.
   Any person can register to platform. Then this users can request blood or become a donor, and they can see their requests in their profile after login

## Limitations and potential problems
1. To maintain the system up-to-date the responsible entity (person, organization, multiple entities) must input new data, and must update the system when they give blood. 
   So, for this reason, adding the logic for patient and donor is required, and it will resolve this issue. 
   How?
   When the patient requests the blood, the system will automatically decrease the quantity of the blood in the clinic. 
   When the donor gives the blood, the system will automatically increase the quantity of the blood in the clinic.
2. Add opening hours for the clinic. That will help to receive the blood in emergency cases.

## How to run the project?

```shell
# Create a virtual environment and install the dependencies.
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate

# Run the server.
python manage.py runserver
```

```shell
# Helpers.
  
# Create a superuser.
python manage.py createsuperuser

# Create a new app.
python manage.py startapp <app_name>

# Create a new migration.
python manage.py makemigrations

# Apply the migrations.
python manage.py migrate

# Run the tests.
python manage.py test

# Run the shell.
python manage.py shell

# Collect the static files.
python manage.py collectstatic
```

## Translations
````shell
django-admin makemessages -l en
django-admin makemessages -l ru
django-admin makemessages -l kg
django-admin compilemessages
````