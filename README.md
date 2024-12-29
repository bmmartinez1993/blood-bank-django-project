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
   * ClinicBlood EMR
     * Clinic (maybe we add region, so that it is easier to filter - faster!)
     * Blood
     * Quantity
3. Later we can add donors, and patients. Donors are the people who will leave the request to submit their blood. And patients are people who leave the request to receive the blood.

## Limitations and potential problems
1. To maintain the system up-to-date the responsible entity (person, organization, multiple entities) must input new data, and must update the system when they give blood. So, for this reason, adding the logic for patient and donor is request. And it will resolve this issue. 
   But now, we will assume that admin is keeping the database up-to-date.
