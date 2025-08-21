# Create setup script and sample data
setup_script = '''<?php
/**
 * Setup Script for Student Attendance Management System
 * Run this script once after database creation to populate sample data
 */

require_once 'config.php';

try {
    $db = new Database();
    $conn = $db->getConnection();
    
    echo "<h1>Student Attendance Management System - Setup</h1>";
    echo "<p>Setting up sample data...</p>";
    
    // Insert sample users
    $users = [
        ['admin', Utils::hashPassword('admin123'), 'admin@school.edu', 'admin', 'System Administrator', '+91-9876543210'],
        ['teacher1', Utils::hashPassword('teacher123'), 'r.anderson@school.edu', 'teacher', 'Dr. Robert Anderson', '+91-9876543220'],
        ['teacher2', Utils::hashPassword('teacher123'), 'l.parker@school.edu', 'teacher', 'Ms. Lisa Parker', '+91-9876543221'],
        ['teacher3', Utils::hashPassword('teacher123'), 'j.wilson@school.edu', 'teacher', 'Mr. James Wilson', '+91-9876543222'],
        ['student1', Utils::hashPassword('student123'), 'john.doe@student.edu', 'student', 'John Doe', '+91-9876543210'],
        ['student2', Utils::hashPassword('student123'), 'jane.smith@student.edu', 'student', 'Jane Smith', '+91-9876543211'],
        ['student3', Utils::hashPassword('student123'), 'mike.j@student.edu', 'student', 'Mike Johnson', '+91-9876543212'],
        ['student4', Utils::hashPassword('student123'), 'sarah.w@student.edu', 'student', 'Sarah Wilson', '+91-9876543213'],
        ['student5', Utils::hashPassword('student123'), 'david.b@student.edu', 'student', 'David Brown', '+91-9876543214']
    ];
    
    $userQuery = "INSERT INTO users (username, password, email, role, full_name, phone, is_active) VALUES (?, ?, ?, ?, ?, ?, 1)";
    $userStmt = $conn->prepare($userQuery);
    
    foreach ($users as $user) {
        $userStmt->execute($user);
    }
    echo "<p>✓ Sample users created</p>";
    
    // Insert sample subjects
    $subjects = [
        ['Mathematics', 'MATH101', 'Advanced Mathematics for Class 10-11'],
        ['English', 'ENG101', 'English Language and Literature'],
        ['Science', 'SCI101', 'General Science and Physics'],
        ['History', 'HIST101', 'World History and Indian History'],
        ['Geography', 'GEO101', 'Physical and Human Geography']
    ];
    
    $subjectQuery = "INSERT INTO subjects (subject_name, subject_code, description) VALUES (?, ?, ?)";
    $subjectStmt = $conn->prepare($subjectQuery);
    
    foreach ($subjects as $subject) {
        $subjectStmt->execute($subject);
    }
    echo "<p>✓ Sample subjects created</p>";
    
    // Insert sample teachers
    $teachers = [
        [2, 'T001', 'Robert', 'Anderson', 'r.anderson@school.edu', '+91-9876543220', '1980-05-15', 'Male', 'PhD Mathematics', 15, '2010-06-01', 75000.00],
        [3, 'T002', 'Lisa', 'Parker', 'l.parker@school.edu', '+91-9876543221', '1985-08-22', 'Female', 'MA English Literature', 8, '2015-07-01', 65000.00],
        [4, 'T003', 'James', 'Wilson', 'j.wilson@school.edu', '+91-9876543222', '1982-03-10', 'Male', 'MSc Physics', 12, '2012-08-01', 70000.00]
    ];
    
    $teacherQuery = "INSERT INTO teachers (user_id, employee_id, first_name, last_name, email, phone, date_of_birth, gender, qualification, experience_years, joining_date, salary) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
    $teacherStmt = $conn->prepare($teacherQuery);
    
    foreach ($teachers as $teacher) {
        $teacherStmt->execute($teacher);
    }
    echo "<p>✓ Sample teachers created</p>";
    
    // Insert sample classes
    $classes = [
        ['10', 'A', 1, '2024-25', 30, 'Room 101'],
        ['10', 'B', 2, '2024-25', 28, 'Room 102'],
        ['11', 'A', 1, '2024-25', 25, 'Room 201'],
        ['11', 'B', 3, '2024-25', 27, 'Room 202']
    ];
    
    $classQuery = "INSERT INTO classes (class_name, section, class_teacher_id, academic_year, capacity, room_number) VALUES (?, ?, ?, ?, ?, ?)";
    $classStmt = $conn->prepare($classQuery);
    
    foreach ($classes as $class) {
        $classStmt->execute($class);
    }
    echo "<p>✓ Sample classes created</p>";
    
    // Insert sample students
    $students = [
        [5, '2024001', 'John', 'Doe', 'john.doe@student.edu', '+91-9876543210', '2008-04-15', 'Male', '123 Main St', 'Mr. John Doe Sr.', '+91-9876543200', 'parent1@email.com', 1, '2024-04-01'],
        [6, '2024002', 'Jane', 'Smith', 'jane.smith@student.edu', '+91-9876543211', '2008-06-20', 'Female', '456 Oak Ave', 'Mrs. Mary Smith', '+91-9876543201', 'parent2@email.com', 1, '2024-04-01'],
        [7, '2024003', 'Mike', 'Johnson', 'mike.j@student.edu', '+91-9876543212', '2008-03-10', 'Male', '789 Pine St', 'Mr. Robert Johnson', '+91-9876543202', 'parent3@email.com', 2, '2024-04-01'],
        [8, '2024004', 'Sarah', 'Wilson', 'sarah.w@student.edu', '+91-9876543213', '2007-07-25', 'Female', '321 Elm St', 'Mrs. Susan Wilson', '+91-9876543203', 'parent4@email.com', 3, '2024-04-01'],
        [9, '2024005', 'David', 'Brown', 'david.b@student.edu', '+91-9876543214', '2007-09-12', 'Male', '654 Maple Ave', 'Mr. Michael Brown', '+91-9876543204', 'parent5@email.com', 4, '2024-04-01']
    ];
    
    $studentQuery = "INSERT INTO students (user_id, roll_number, first_name, last_name, email, phone, date_of_birth, gender, address, parent_name, parent_phone, parent_email, class_id, admission_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
    $studentStmt = $conn->prepare($studentQuery);
    
    foreach ($students as $student) {
        $studentStmt->execute($student);
    }
    echo "<p>✓ Sample students created</p>";
    
    // Insert class-subject-teacher mappings
    $classSubjects = [
        [1, 1, 1, '2024-25', '09:00:00', 'Monday,Wednesday,Friday'],
        [1, 2, 2, '2024-25', '10:00:00', 'Tuesday,Thursday'],
        [2, 2, 2, '2024-25', '09:00:00', 'Monday,Wednesday,Friday'],
        [2, 3, 3, '2024-25', '11:00:00', 'Tuesday,Thursday'],
        [3, 1, 1, '2024-25', '10:00:00', 'Monday,Wednesday,Friday'],
        [4, 3, 3, '2024-25', '09:00:00', 'Monday,Wednesday,Friday']
    ];
    
    $classSubjectQuery = "INSERT INTO class_subjects (class_id, subject_id, teacher_id, academic_year, schedule_time, schedule_days) VALUES (?, ?, ?, ?, ?, ?)";
    $classSubjectStmt = $conn->prepare($classSubjectQuery);
    
    foreach ($classSubjects as $cs) {
        $classSubjectStmt->execute($cs);
    }
    echo "<p>✓ Class-subject mappings created</p>";
    
    // Insert student enrollments
    $enrollments = [
        [1, 1, '2024-25', '2024-04-01'],
        [2, 1, '2024-25', '2024-04-01'],
        [3, 2, '2024-25', '2024-04-01'],
        [4, 3, '2024-25', '2024-04-01'],
        [5, 4, '2024-25', '2024-04-01']
    ];
    
    $enrollmentQuery = "INSERT INTO student_enrollments (student_id, class_id, academic_year, enrollment_date, status) VALUES (?, ?, ?, ?, 'active')";
    $enrollmentStmt = $conn->prepare($enrollmentQuery);
    
    foreach ($enrollments as $enrollment) {
        $enrollmentStmt->execute($enrollment);
    }
    echo "<p>✓ Student enrollments created</p>";
    
    // Insert sample attendance sessions
    $sessions = [
        [1, 1, 1, '2024-08-19', '09:00:00', 60, 'lecture', 'Introduction to Algebra', 'completed'],
        [1, 1, 1, '2024-08-18', '09:00:00', 60, 'lecture', 'Basic Mathematics Review', 'completed'],
        [2, 2, 2, '2024-08-19', '09:00:00', 60, 'lecture', 'English Grammar Basics', 'completed']
    ];
    
    $sessionQuery = "INSERT INTO attendance_sessions (class_id, subject_id, teacher_id, session_date, session_time, session_duration, session_type, topic, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)";
    $sessionStmt = $conn->prepare($sessionQuery);
    
    foreach ($sessions as $session) {
        $sessionStmt->execute($session);
    }
    echo "<p>✓ Sample attendance sessions created</p>";
    
    // Insert sample attendance records
    $attendanceRecords = [
        [1, 1, 'present', 2, 'On time'],
        [1, 2, 'present', 2, 'On time'],
        [2, 1, 'present', 2, 'On time'],
        [2, 2, 'absent', 2, 'No reason provided'],
        [3, 3, 'late', 3, 'Traffic delay']
    ];
    
    $attendanceQuery = "INSERT INTO attendance_records (session_id, student_id, attendance_status, marked_by, remarks) VALUES (?, ?, ?, ?, ?)";
    $attendanceStmt = $conn->prepare($attendanceQuery);
    
    foreach ($attendanceRecords as $record) {
        $attendanceStmt->execute($record);
    }
    echo "<p>✓ Sample attendance records created</p>";
    
    echo "<h2>Setup Complete!</h2>";
    echo "<p><strong>Login Credentials:</strong></p>";
    echo "<ul>";
    echo "<li><strong>Admin:</strong> admin / admin123</li>";
    echo "<li><strong>Teacher:</strong> teacher1 / teacher123</li>";
    echo "<li><strong>Student:</strong> student1 / student123</li>";
    echo "</ul>";
    echo "<p><a href='login.php'>Go to Login Page</a></p>";
    echo "<p><a href='index.html'>View Frontend Demo</a></p>";
    
} catch (Exception $e) {
    echo "<p style='color: red;'>Error: " . $e->getMessage() . "</p>";
}
?>'''

# Save the setup script
with open('setup.php', 'w') as f:
    f.write(setup_script)

print("Setup script created successfully!")
print("File saved as: setup.php")

# Create a quick installation guide
install_guide = '''# Quick Installation Guide

## For XAMPP Users:

1. **Download XAMPP** and install it
2. **Start Apache and MySQL** services from XAMPP Control Panel
3. **Copy project files** to `C:/xampp/htdocs/attendance-system/`
4. **Create database**:
   - Open http://localhost/phpmyadmin
   - Create database named `student_attendance_db`
   - Import `database_schema.sql` file
5. **Run setup**:
   - Open http://localhost/attendance-system/setup.php
   - This will create sample data
6. **Access system**:
   - Open http://localhost/attendance-system/login.php
   - Use demo credentials to login

## For WAMP Users:

1. **Download WAMP** and install it
2. **Start all services** from WAMP System Tray
3. **Copy project files** to `C:/wamp64/www/attendance-system/`
4. Follow steps 4-6 above

## For LAMP/Linux Users:

1. **Install Apache, MySQL, PHP**:
   ```bash
   sudo apt update
   sudo apt install apache2 mysql-server php php-mysql
   ```
2. **Copy project files** to `/var/www/html/attendance-system/`
3. **Set permissions**:
   ```bash
   sudo chown -R www-data:www-data /var/www/html/attendance-system/
   sudo chmod -R 755 /var/www/html/attendance-system/
   ```
4. Follow database setup steps above

## Demo Credentials:
- **Admin**: admin / admin123
- **Teacher**: teacher1 / teacher123  
- **Student**: student1 / student123
'''

with open('INSTALL.md', 'w') as f:
    f.write(install_guide)

print("Installation guide created successfully!")
print("File saved as: INSTALL.md")

# Create a summary of all created files
summary = '''
📁 STUDENT ATTENDANCE MANAGEMENT SYSTEM - PROJECT FILES CREATED:

🎨 FRONTEND FILES:
✅ index.html - Complete web application (via create_client_app)
✅ style.css - Comprehensive styling system
✅ app.js - JavaScript functionality and logic

🔧 BACKEND FILES:
✅ config.php - Database configuration and utility classes
✅ auth.php - Authentication system with login/logout
✅ api.php - Main API endpoints for data operations
✅ login.php - PHP login page with AJAX integration
✅ setup.php - Database setup script with sample data

🗄️ DATABASE FILES:
✅ database_schema.sql - Complete MySQL database schema

📖 DOCUMENTATION:
✅ README.md - Comprehensive project documentation
✅ INSTALL.md - Quick installation guide

🚀 FEATURES INCLUDED:
✅ Multi-role authentication (Admin, Teacher, Student)
✅ Student management (CRUD operations)
✅ Teacher management and assignments
✅ Class and subject management
✅ Attendance tracking and marking
✅ Real-time reports and analytics
✅ Leave management system
✅ Responsive design for all devices
✅ Security features (password hashing, SQL injection prevention)
✅ Session management with role-based access control

🛠️ TECHNOLOGY STACK:
✅ Frontend: HTML5, CSS3, JavaScript, Chart.js
✅ Backend: PHP 7.4+, MySQL 8.0+
✅ Security: PDO, password_hash(), session management
✅ Styling: Modern CSS with Flexbox/Grid layouts

📱 USER INTERFACES:
✅ Admin Dashboard - Complete system management
✅ Teacher Dashboard - Class and attendance management  
✅ Student Dashboard - Personal attendance tracking
✅ Login System - Role-based authentication

The project is now complete and ready for deployment! 🎉
'''

print(summary)