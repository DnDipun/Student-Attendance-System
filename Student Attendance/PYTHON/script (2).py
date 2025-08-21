# Create PHP login and authentication system
php_auth = '''<?php
/**
 * Authentication System
 * Student Attendance Management System
 */

require_once 'config.php';

/**
 * Authentication Class
 */
class Auth {
    private $db;
    
    public function __construct() {
        $database = new Database();
        $this->db = $database->getConnection();
    }
    
    /**
     * User login
     */
    public function login($username, $password, $role) {
        try {
            // Validate input
            if (empty($username) || empty($password) || empty($role)) {
                return Response::validation('All fields are required');
            }
            
            // Check user credentials
            $query = "SELECT u.*, s.student_id, t.teacher_id 
                     FROM users u 
                     LEFT JOIN students s ON u.user_id = s.user_id 
                     LEFT JOIN teachers t ON u.user_id = t.user_id 
                     WHERE u.username = ? AND u.role = ? AND u.is_active = 1";
            
            $stmt = $this->db->prepare($query);
            $stmt->execute([$username, $role]);
            $user = $stmt->fetch();
            
            if (!$user) {
                Utils::logActivity(0, 'Failed Login Attempt', "Username: $username, Role: $role");
                return Response::error('Invalid credentials');
            }
            
            // Verify password
            if (!Utils::verifyPassword($password, $user['password'])) {
                Utils::logActivity($user['user_id'], 'Failed Login Attempt', 'Wrong password');
                return Response::error('Invalid credentials');
            }
            
            // Set session data
            SessionManager::set('user_id', $user['user_id']);
            SessionManager::set('username', $user['username']);
            SessionManager::set('role', $user['role']);
            SessionManager::set('full_name', $user['full_name']);
            SessionManager::set('email', $user['email']);
            
            // Set role-specific session data
            if ($role == 'student' && $user['student_id']) {
                SessionManager::set('student_id', $user['student_id']);
            } elseif ($role == 'teacher' && $user['teacher_id']) {
                SessionManager::set('teacher_id', $user['teacher_id']);
            }
            
            // Update last login
            $updateQuery = "UPDATE users SET updated_at = NOW() WHERE user_id = ?";
            $updateStmt = $this->db->prepare($updateQuery);
            $updateStmt->execute([$user['user_id']]);
            
            Utils::logActivity($user['user_id'], 'Login', 'User logged in successfully');
            
            return Response::success('Login successful', [
                'user_id' => $user['user_id'],
                'role' => $user['role'],
                'full_name' => $user['full_name'],
                'redirect' => $this->getRedirectUrl($user['role'])
            ]);
            
        } catch (Exception $e) {
            return Response::error('Login failed: ' . $e->getMessage());
        }
    }
    
    /**
     * User logout
     */
    public function logout() {
        $userId = SessionManager::get('user_id');
        if ($userId) {
            Utils::logActivity($userId, 'Logout', 'User logged out');
        }
        SessionManager::destroy();
        return Response::success('Logout successful');
    }
    
    /**
     * Get redirect URL based on role
     */
    private function getRedirectUrl($role) {
        switch ($role) {
            case 'admin':
                return 'admin/dashboard.php';
            case 'teacher':
                return 'teacher/dashboard.php';
            case 'student':
                return 'student/dashboard.php';
            default:
                return 'index.php';
        }
    }
    
    /**
     * Change password
     */
    public function changePassword($userId, $currentPassword, $newPassword) {
        try {
            // Get current password hash
            $query = "SELECT password FROM users WHERE user_id = ?";
            $stmt = $this->db->prepare($query);
            $stmt->execute([$userId]);
            $user = $stmt->fetch();
            
            if (!$user) {
                return Response::error('User not found');
            }
            
            // Verify current password
            if (!Utils::verifyPassword($currentPassword, $user['password'])) {
                return Response::error('Current password is incorrect');
            }
            
            // Validate new password
            if (strlen($newPassword) < 6) {
                return Response::validation('New password must be at least 6 characters long');
            }
            
            // Update password
            $hashedPassword = Utils::hashPassword($newPassword);
            $updateQuery = "UPDATE users SET password = ?, updated_at = NOW() WHERE user_id = ?";
            $updateStmt = $this->db->prepare($updateQuery);
            $updateStmt->execute([$hashedPassword, $userId]);
            
            Utils::logActivity($userId, 'Password Changed', 'User changed password');
            
            return Response::success('Password changed successfully');
            
        } catch (Exception $e) {
            return Response::error('Failed to change password: ' . $e->getMessage());
        }
    }
    
    /**
     * Reset password (for admin use)
     */
    public function resetPassword($userId, $newPassword = null) {
        try {
            if (!$newPassword) {
                $newPassword = Utils::generatePassword();
            }
            
            $hashedPassword = Utils::hashPassword($newPassword);
            
            $query = "UPDATE users SET password = ?, updated_at = NOW() WHERE user_id = ?";
            $stmt = $this->db->prepare($query);
            $stmt->execute([$hashedPassword, $userId]);
            
            Utils::logActivity(SessionManager::get('user_id'), 'Password Reset', "Reset password for user ID: $userId");
            
            return Response::success('Password reset successfully', ['new_password' => $newPassword]);
            
        } catch (Exception $e) {
            return Response::error('Failed to reset password: ' . $e->getMessage());
        }
    }
}

// Handle AJAX requests
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $auth = new Auth();
    
    // Get JSON input
    $input = json_decode(file_get_contents('php://input'), true);
    
    if (!$input) {
        Utils::jsonResponse(Response::error('Invalid JSON input'), 400);
    }
    
    $action = $input['action'] ?? '';
    
    switch ($action) {
        case 'login':
            $result = $auth->login(
                $input['username'] ?? '',
                $input['password'] ?? '',
                $input['role'] ?? ''
            );
            Utils::jsonResponse($result);
            break;
            
        case 'logout':
            $result = $auth->logout();
            Utils::jsonResponse($result);
            break;
            
        case 'change_password':
            SessionManager::requireLogin();
            $result = $auth->changePassword(
                SessionManager::get('user_id'),
                $input['current_password'] ?? '',
                $input['new_password'] ?? ''
            );
            Utils::jsonResponse($result);
            break;
            
        case 'reset_password':
            SessionManager::requireRole(['admin']);
            $result = $auth->resetPassword(
                $input['user_id'] ?? '',
                $input['new_password'] ?? null
            );
            Utils::jsonResponse($result);
            break;
            
        default:
            Utils::jsonResponse(Response::error('Invalid action'), 400);
    }
}
?>'''

# Save the PHP auth file
with open('auth.php', 'w') as f:
    f.write(php_auth)

print("PHP authentication file created successfully!")
print("File saved as: auth.php")