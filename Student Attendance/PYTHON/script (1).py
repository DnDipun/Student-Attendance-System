# Create PHP configuration and database connection file
php_config = '''<?php
/**
 * Database Configuration File
 * Student Attendance Management System
 */

// Database Configuration
define('DB_HOST', 'localhost');
define('DB_NAME', 'student_attendance_db');
define('DB_USER', 'root');
define('DB_PASS', '');

// Application Configuration
define('APP_NAME', 'Student Attendance Management System');
define('APP_VERSION', '1.0.0');
define('BASE_URL', 'http://localhost/attendance-system/');

// Security Configuration
define('SECRET_KEY', 'your-secret-key-here-change-this');
define('SESSION_TIMEOUT', 3600); // 1 hour in seconds

// Email Configuration (for notifications)
define('SMTP_HOST', 'smtp.gmail.com');
define('SMTP_PORT', 587);
define('SMTP_USERNAME', 'your-email@gmail.com');
define('SMTP_PASSWORD', 'your-app-password');

// File Upload Configuration
define('MAX_FILE_SIZE', 5242880); // 5MB in bytes
define('UPLOAD_PATH', 'uploads/');

// Timezone
date_default_timezone_set('Asia/Kolkata');

// Error Reporting (Disable in production)
error_reporting(E_ALL);
ini_set('display_errors', 1);

/**
 * Database Connection Class
 */
class Database {
    private $host = DB_HOST;
    private $db_name = DB_NAME;
    private $username = DB_USER;
    private $password = DB_PASS;
    private $conn = null;
    
    /**
     * Get database connection
     */
    public function getConnection() {
        if ($this->conn == null) {
            try {
                $this->conn = new PDO(
                    "mysql:host=" . $this->host . ";dbname=" . $this->db_name,
                    $this->username,
                    $this->password
                );
                $this->conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
                $this->conn->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);
            } catch(PDOException $e) {
                throw new Exception("Connection failed: " . $e->getMessage());
            }
        }
        return $this->conn;
    }
    
    /**
     * Close database connection
     */
    public function closeConnection() {
        $this->conn = null;
    }
}

/**
 * Session Management
 */
class SessionManager {
    
    public static function start() {
        if (session_status() == PHP_SESSION_NONE) {
            session_start();
        }
    }
    
    public static function set($key, $value) {
        self::start();
        $_SESSION[$key] = $value;
    }
    
    public static function get($key, $default = null) {
        self::start();
        return isset($_SESSION[$key]) ? $_SESSION[$key] : $default;
    }
    
    public static function has($key) {
        self::start();
        return isset($_SESSION[$key]);
    }
    
    public static function remove($key) {
        self::start();
        if (isset($_SESSION[$key])) {
            unset($_SESSION[$key]);
        }
    }
    
    public static function destroy() {
        self::start();
        session_destroy();
    }
    
    public static function isLoggedIn() {
        return self::has('user_id') && self::has('role');
    }
    
    public static function requireLogin() {
        if (!self::isLoggedIn()) {
            header('Location: login.php');
            exit();
        }
    }
    
    public static function requireRole($roles) {
        self::requireLogin();
        $userRole = self::get('role');
        if (is_string($roles)) {
            $roles = [$roles];
        }
        if (!in_array($userRole, $roles)) {
            header('Location: unauthorized.php');
            exit();
        }
    }
}

/**
 * Utility Functions
 */
class Utils {
    
    /**
     * Sanitize input data
     */
    public static function sanitize($data) {
        $data = trim($data);
        $data = stripslashes($data);
        $data = htmlspecialchars($data);
        return $data;
    }
    
    /**
     * Validate email format
     */
    public static function validateEmail($email) {
        return filter_var($email, FILTER_VALIDATE_EMAIL) !== false;
    }
    
    /**
     * Generate random password
     */
    public static function generatePassword($length = 8) {
        $chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
        return substr(str_shuffle($chars), 0, $length);
    }
    
    /**
     * Hash password securely
     */
    public static function hashPassword($password) {
        return password_hash($password, PASSWORD_DEFAULT);
    }
    
    /**
     * Verify password
     */
    public static function verifyPassword($password, $hash) {
        return password_verify($password, $hash);
    }
    
    /**
     * Format date for display
     */
    public static function formatDate($date, $format = 'Y-m-d') {
        if (empty($date)) return '';
        return date($format, strtotime($date));
    }
    
    /**
     * Get current academic year
     */
    public static function getCurrentAcademicYear() {
        $currentMonth = date('m');
        $currentYear = date('Y');
        
        if ($currentMonth >= 4) {
            return $currentYear . '-' . ($currentYear + 1);
        } else {
            return ($currentYear - 1) . '-' . $currentYear;
        }
    }
    
    /**
     * Send JSON response
     */
    public static function jsonResponse($data, $statusCode = 200) {
        http_response_code($statusCode);
        header('Content-Type: application/json');
        echo json_encode($data);
        exit();
    }
    
    /**
     * Log activity
     */
    public static function logActivity($userId, $action, $details = '') {
        $db = new Database();
        $conn = $db->getConnection();
        
        $query = "INSERT INTO activity_logs (user_id, action, details, ip_address) VALUES (?, ?, ?, ?)";
        $stmt = $conn->prepare($query);
        $stmt->execute([$userId, $action, $details, $_SERVER['REMOTE_ADDR']]);
    }
}

/**
 * Response helper class
 */
class Response {
    
    public static function success($message = 'Success', $data = null) {
        return [
            'status' => 'success',
            'message' => $message,
            'data' => $data
        ];
    }
    
    public static function error($message = 'Error occurred', $errors = null) {
        return [
            'status' => 'error',
            'message' => $message,
            'errors' => $errors
        ];
    }
    
    public static function validation($message = 'Validation failed', $errors = []) {
        return [
            'status' => 'validation_error',
            'message' => $message,
            'errors' => $errors
        ];
    }
}

// Global database instance
$database = new Database();
$db = $database->getConnection();
?>'''

# Save the PHP config file
with open('config.php', 'w') as f:
    f.write(php_config)

print("PHP configuration file created successfully!")
print("File saved as: config.php")