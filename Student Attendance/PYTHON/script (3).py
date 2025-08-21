# Create main API file for attendance operations
php_api = '''<?php
/**
 * Main API File for Attendance Management
 * Student Attendance Management System
 */

require_once 'config.php';

/**
 * Student Management Class
 */
class StudentManager {
    private $db;
    
    public function __construct() {
        $database = new Database();
        $this->db = $database->getConnection();
    }
    
    /**
     * Get all students
     */
    public function getAllStudents($classId = null) {
        try {
            $query = "SELECT s.*, c.class_name, c.section, u.email, u.phone 
                     FROM students s 
                     LEFT JOIN classes c ON s.class_id = c.class_id 
                     LEFT JOIN users u ON s.user_id = u.user_id 
                     WHERE s.is_active = 1";
            
            $params = [];
            if ($classId) {
                $query .= " AND s.class_id = ?";
                $params[] = $classId;
            }
            
            $query .= " ORDER BY s.first_name, s.last_name";
            
            $stmt = $this->db->prepare($query);
            $stmt->execute($params);
            $students = $stmt->fetchAll();
            
            return Response::success('Students retrieved successfully', $students);
            
        } catch (Exception $e) {
            return Response::error('Failed to retrieve students: ' . $e->getMessage());
        }
    }
    
    /**
     * Add new student
     */
    public function addStudent($data) {
        try {
            // Validate required fields
            $required = ['roll_number', 'first_name', 'last_name', 'email', 'class_id'];
            foreach ($required as $field) {
                if (empty($data[$field])) {
                    return Response::validation("$field is required");
                }
            }
            
            // Check if roll number already exists
            $checkQuery = "SELECT student_id FROM students WHERE roll_number = ?";
            $checkStmt = $this->db->prepare($checkQuery);
            $checkStmt->execute([$data['roll_number']]);
            if ($checkStmt->fetch()) {
                return Response::validation('Roll number already exists');
            }
            
            $this->db->beginTransaction();
            
            // Create user account
            $password = Utils::hashPassword($data['password'] ?? Utils::generatePassword());
            $userQuery = "INSERT INTO users (username, password, email, role, full_name, phone, is_active) 
                         VALUES (?, ?, ?, 'student', ?, ?, 1)";
            $userStmt = $this->db->prepare($userQuery);
            $userStmt->execute([
                $data['roll_number'],
                $password,
                $data['email'],
                $data['first_name'] . ' ' . $data['last_name'],
                $data['phone'] ?? ''
            ]);
            
            $userId = $this->db->lastInsertId();
            
            // Create student record
            $studentQuery = "INSERT INTO students (user_id, roll_number, first_name, last_name, email, phone, 
                            date_of_birth, gender, address, parent_name, parent_phone, parent_email, 
                            class_id, admission_date, is_active) 
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)";
            
            $studentStmt = $this->db->prepare($studentQuery);
            $studentStmt->execute([
                $userId,
                $data['roll_number'],
                $data['first_name'],
                $data['last_name'],
                $data['email'],
                $data['phone'] ?? '',
                $data['date_of_birth'] ?? null,
                $data['gender'] ?? '',
                $data['address'] ?? '',
                $data['parent_name'] ?? '',
                $data['parent_phone'] ?? '',
                $data['parent_email'] ?? '',
                $data['class_id'],
                $data['admission_date'] ?? date('Y-m-d')
            ]);
            
            $studentId = $this->db->lastInsertId();
            
            // Enroll student in class
            $enrollQuery = "INSERT INTO student_enrollments (student_id, class_id, academic_year, enrollment_date, status) 
                           VALUES (?, ?, ?, ?, 'active')";
            $enrollStmt = $this->db->prepare($enrollQuery);
            $enrollStmt->execute([
                $studentId,
                $data['class_id'],
                Utils::getCurrentAcademicYear(),
                date('Y-m-d')
            ]);
            
            $this->db->commit();
            
            Utils::logActivity(SessionManager::get('user_id'), 'Student Added', "Added student: {$data['roll_number']}");
            
            return Response::success('Student added successfully', ['student_id' => $studentId]);
            
        } catch (Exception $e) {
            $this->db->rollBack();
            return Response::error('Failed to add student: ' . $e->getMessage());
        }
    }
    
    /**
     * Update student
     */
    public function updateStudent($studentId, $data) {
        try {
            $query = "UPDATE students SET 
                     first_name = ?, last_name = ?, email = ?, phone = ?, 
                     date_of_birth = ?, gender = ?, address = ?, 
                     parent_name = ?, parent_phone = ?, parent_email = ?, 
                     class_id = ?, updated_at = NOW() 
                     WHERE student_id = ?";
            
            $stmt = $this->db->prepare($query);
            $stmt->execute([
                $data['first_name'],
                $data['last_name'],
                $data['email'],
                $data['phone'] ?? '',
                $data['date_of_birth'] ?? null,
                $data['gender'] ?? '',
                $data['address'] ?? '',
                $data['parent_name'] ?? '',
                $data['parent_phone'] ?? '',
                $data['parent_email'] ?? '',
                $data['class_id'],
                $studentId
            ]);
            
            Utils::logActivity(SessionManager::get('user_id'), 'Student Updated', "Updated student ID: $studentId");
            
            return Response::success('Student updated successfully');
            
        } catch (Exception $e) {
            return Response::error('Failed to update student: ' . $e->getMessage());
        }
    }
    
    /**
     * Delete student (soft delete)
     */
    public function deleteStudent($studentId) {
        try {
            $query = "UPDATE students SET is_active = 0, updated_at = NOW() WHERE student_id = ?";
            $stmt = $this->db->prepare($query);
            $stmt->execute([$studentId]);
            
            // Also deactivate user account
            $userQuery = "UPDATE users u INNER JOIN students s ON u.user_id = s.user_id 
                         SET u.is_active = 0 WHERE s.student_id = ?";
            $userStmt = $this->db->prepare($userQuery);
            $userStmt->execute([$studentId]);
            
            Utils::logActivity(SessionManager::get('user_id'), 'Student Deleted', "Deleted student ID: $studentId");
            
            return Response::success('Student deleted successfully');
            
        } catch (Exception $e) {
            return Response::error('Failed to delete student: ' . $e->getMessage());
        }
    }
}

/**
 * Attendance Management Class
 */
class AttendanceManager {
    private $db;
    
    public function __construct() {
        $database = new Database();
        $this->db = $database->getConnection();
    }
    
    /**
     * Create attendance session
     */
    public function createSession($data) {
        try {
            $query = "INSERT INTO attendance_sessions 
                     (class_id, subject_id, teacher_id, session_date, session_time, session_duration, 
                      session_type, topic, status) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'scheduled')";
            
            $stmt = $this->db->prepare($query);
            $stmt->execute([
                $data['class_id'],
                $data['subject_id'],
                $data['teacher_id'],
                $data['session_date'],
                $data['session_time'],
                $data['session_duration'] ?? 60,
                $data['session_type'] ?? 'lecture',
                $data['topic'] ?? ''
            ]);
            
            $sessionId = $this->db->lastInsertId();
            
            Utils::logActivity(SessionManager::get('user_id'), 'Session Created', "Created session ID: $sessionId");
            
            return Response::success('Session created successfully', ['session_id' => $sessionId]);
            
        } catch (Exception $e) {
            return Response::error('Failed to create session: ' . $e->getMessage());
        }
    }
    
    /**
     * Mark attendance for students
     */
    public function markAttendance($sessionId, $attendanceData) {
        try {
            $this->db->beginTransaction();
            
            // Update session status
            $sessionQuery = "UPDATE attendance_sessions SET status = 'ongoing' WHERE session_id = ?";
            $sessionStmt = $this->db->prepare($sessionQuery);
            $sessionStmt->execute([$sessionId]);
            
            // Insert attendance records
            $attendanceQuery = "INSERT INTO attendance_records 
                               (session_id, student_id, attendance_status, marked_by, remarks) 
                               VALUES (?, ?, ?, ?, ?) 
                               ON DUPLICATE KEY UPDATE 
                               attendance_status = VALUES(attendance_status), 
                               marked_by = VALUES(marked_by), 
                               remarks = VALUES(remarks), 
                               updated_at = NOW()";
            
            $attendanceStmt = $this->db->prepare($attendanceQuery);
            
            foreach ($attendanceData as $record) {
                $attendanceStmt->execute([
                    $sessionId,
                    $record['student_id'],
                    $record['status'],
                    SessionManager::get('user_id'),
                    $record['remarks'] ?? ''
                ]);
            }
            
            // Complete the session
            $completeQuery = "UPDATE attendance_sessions SET status = 'completed' WHERE session_id = ?";
            $completeStmt = $this->db->prepare($completeQuery);
            $completeStmt->execute([$sessionId]);
            
            $this->db->commit();
            
            Utils::logActivity(SessionManager::get('user_id'), 'Attendance Marked', "Marked attendance for session: $sessionId");
            
            return Response::success('Attendance marked successfully');
            
        } catch (Exception $e) {
            $this->db->rollBack();
            return Response::error('Failed to mark attendance: ' . $e->getMessage());
        }
    }
    
    /**
     * Get attendance report
     */
    public function getAttendanceReport($filters = []) {
        try {
            $query = "SELECT ar.*, s.roll_number, s.first_name, s.last_name, 
                            sub.subject_name, c.class_name, c.section, 
                            ases.session_date, ases.session_time, ases.topic 
                     FROM attendance_records ar 
                     JOIN students s ON ar.student_id = s.student_id 
                     JOIN attendance_sessions ases ON ar.session_id = ases.session_id 
                     JOIN subjects sub ON ases.subject_id = sub.subject_id 
                     JOIN classes c ON ases.class_id = c.class_id 
                     WHERE 1=1";
            
            $params = [];
            
            if (!empty($filters['class_id'])) {
                $query .= " AND ases.class_id = ?";
                $params[] = $filters['class_id'];
            }
            
            if (!empty($filters['subject_id'])) {
                $query .= " AND ases.subject_id = ?";
                $params[] = $filters['subject_id'];
            }
            
            if (!empty($filters['student_id'])) {
                $query .= " AND ar.student_id = ?";
                $params[] = $filters['student_id'];
            }
            
            if (!empty($filters['date_from'])) {
                $query .= " AND ases.session_date >= ?";
                $params[] = $filters['date_from'];
            }
            
            if (!empty($filters['date_to'])) {
                $query .= " AND ases.session_date <= ?";
                $params[] = $filters['date_to'];
            }
            
            $query .= " ORDER BY ases.session_date DESC, ases.session_time DESC";
            
            $stmt = $this->db->prepare($query);
            $stmt->execute($params);
            $records = $stmt->fetchAll();
            
            return Response::success('Attendance report retrieved successfully', $records);
            
        } catch (Exception $e) {
            return Response::error('Failed to retrieve attendance report: ' . $e->getMessage());
        }
    }
    
    /**
     * Get attendance statistics
     */
    public function getAttendanceStats($studentId, $subjectId = null) {
        try {
            $query = "SELECT 
                        COUNT(*) as total_sessions,
                        SUM(CASE WHEN ar.attendance_status = 'present' THEN 1 ELSE 0 END) as present_count,
                        SUM(CASE WHEN ar.attendance_status = 'absent' THEN 1 ELSE 0 END) as absent_count,
                        SUM(CASE WHEN ar.attendance_status = 'late' THEN 1 ELSE 0 END) as late_count,
                        ROUND((SUM(CASE WHEN ar.attendance_status = 'present' THEN 1 ELSE 0 END) / COUNT(*)) * 100, 2) as attendance_percentage
                     FROM attendance_records ar 
                     JOIN attendance_sessions ases ON ar.session_id = ases.session_id 
                     WHERE ar.student_id = ?";
            
            $params = [$studentId];
            
            if ($subjectId) {
                $query .= " AND ases.subject_id = ?";
                $params[] = $subjectId;
            }
            
            $stmt = $this->db->prepare($query);
            $stmt->execute($params);
            $stats = $stmt->fetch();
            
            return Response::success('Attendance statistics retrieved successfully', $stats);
            
        } catch (Exception $e) {
            return Response::error('Failed to retrieve attendance statistics: ' . $e->getMessage());
        }
    }
}

// Handle API requests
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    SessionManager::requireLogin();
    
    $input = json_decode(file_get_contents('php://input'), true);
    
    if (!$input) {
        Utils::jsonResponse(Response::error('Invalid JSON input'), 400);
    }
    
    $action = $input['action'] ?? '';
    $module = $input['module'] ?? '';
    
    // Student Management
    if ($module == 'student') {
        $studentManager = new StudentManager();
        
        switch ($action) {
            case 'list':
                $result = $studentManager->getAllStudents($input['class_id'] ?? null);
                Utils::jsonResponse($result);
                break;
                
            case 'add':
                SessionManager::requireRole(['admin', 'teacher']);
                $result = $studentManager->addStudent($input['data']);
                Utils::jsonResponse($result);
                break;
                
            case 'update':
                SessionManager::requireRole(['admin', 'teacher']);
                $result = $studentManager->updateStudent($input['student_id'], $input['data']);
                Utils::jsonResponse($result);
                break;
                
            case 'delete':
                SessionManager::requireRole(['admin']);
                $result = $studentManager->deleteStudent($input['student_id']);
                Utils::jsonResponse($result);
                break;
        }
    }
    
    // Attendance Management
    if ($module == 'attendance') {
        $attendanceManager = new AttendanceManager();
        
        switch ($action) {
            case 'create_session':
                SessionManager::requireRole(['admin', 'teacher']);
                $result = $attendanceManager->createSession($input['data']);
                Utils::jsonResponse($result);
                break;
                
            case 'mark_attendance':
                SessionManager::requireRole(['admin', 'teacher']);
                $result = $attendanceManager->markAttendance($input['session_id'], $input['attendance_data']);
                Utils::jsonResponse($result);
                break;
                
            case 'report':
                $result = $attendanceManager->getAttendanceReport($input['filters'] ?? []);
                Utils::jsonResponse($result);
                break;
                
            case 'stats':
                $result = $attendanceManager->getAttendanceStats(
                    $input['student_id'], 
                    $input['subject_id'] ?? null
                );
                Utils::jsonResponse($result);
                break;
        }
    }
    
    Utils::jsonResponse(Response::error('Invalid module or action'), 400);
}

// Handle GET requests
if ($_SERVER['REQUEST_METHOD'] == 'GET') {
    SessionManager::requireLogin();
    
    $module = $_GET['module'] ?? '';
    $action = $_GET['action'] ?? '';
    
    if ($module == 'student' && $action == 'list') {
        $studentManager = new StudentManager();
        $result = $studentManager->getAllStudents($_GET['class_id'] ?? null);
        Utils::jsonResponse($result);
    }
    
    if ($module == 'attendance' && $action == 'report') {
        $attendanceManager = new AttendanceManager();
        $result = $attendanceManager->getAttendanceReport($_GET);
        Utils::jsonResponse($result);
    }
}
?>'''

# Save the PHP API file
with open('api.php', 'w') as f:
    f.write(php_api)

print("PHP API file created successfully!")
print("File saved as: api.php")