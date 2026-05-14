public class LeaveManagement {

    public static void applyLeave() {

        Student__c stu = new Student__c(
            Name = 'Rahul Sharma',
            Roll_Number__c = 101,
            Department__c = 'Computer',
            Email__c = 'rahul@gmail.com'
        );

        insert stu;

        Leave_Request__c lr = new Leave_Request__c(
            Student__c = stu.Id,
            Leave_Date__c = Date.today(),
            Reason__c = 'Medical Leave',
            Status__c = 'Pending'
        );

        insert lr;

        System.debug('Leave Applied Successfully');
    }
}
