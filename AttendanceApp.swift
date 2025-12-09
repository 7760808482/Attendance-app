import Foundation
import Combine

// MARK: - Student Model
struct Student: Identifiable, Codable {
    var id: UUID = UUID()
    var rollNumber: Int
    var name: String
    var totalPresent: Int = 0

    init(id: UUID = UUID(), rollNumber: Int, name: String, totalPresent: Int = 0) {
        self.id = id
        self.rollNumber = rollNumber
        self.name = name
        self.totalPresent = totalPresent
    }
}

// MARK: - Daily Attendance Record
struct AttendanceRecord: Identifiable, Codable {
    var id: UUID = UUID()
    var date: String                     // "YYYY-MM-DD"
    var presentStudents: [Int] = []      // Roll numbers
    var absentStudents: [Int] = []       // Roll numbers

    init(id: UUID = UUID(), date: String,
         presentStudents: [Int] = [],
         absentStudents: [Int] = []) {

        self.id = id
        self.date = date
        self.presentStudents = presentStudents
        self.absentStudents = absentStudents
    }
}

// MARK: - Global App Data Model
class AppData: ObservableObject {

    @Published var students: [Student] = []
    @Published var attendanceHistory: [AttendanceRecord] = []
    @Published var totalClasses: Int = 0

    // UserDefaults keys
    private let studentsKey = "students_v1"
    private let attendanceKey = "attendance_v1"

    init() {
        loadStudents()
        loadAttendance()
    }

    // MARK: - Load Students
    func loadStudents() {
        if let data = UserDefaults.standard.data(forKey: studentsKey),
           let decoded = try? JSONDecoder().decode([Student].self, from: data) {

            students = decoded

        } else {
            // Default: 70 students — teacher will change real names later
            students = (1...70).map { Student(rollNumber: $0, name: "Student \($0)") }
        }
    }

    // MARK: - Save Students
    func saveStudents() {
        if let encoded = try? JSONEncoder().encode(students) {
            UserDefaults.standard.set(encoded, forKey: studentsKey)
        }
    }

    // MARK: - Load Attendance Records
    func loadAttendance() {
        if let data = UserDefaults.standard.data(forKey: attendanceKey),
           let decoded = try? JSONDecoder().decode([AttendanceRecord].self, from: data) {

            attendanceHistory = decoded
            totalClasses = decoded.count

        } else {
            attendanceHistory = []
            totalClasses = 0
        }
    }

    // MARK: - Save Attendance Records
    func saveAttendance() {
        if let encoded = try? JSONEncoder().encode(attendanceHistory) {
            UserDefaults.standard.set(encoded, forKey: attendanceKey)
        }
    }

    // MARK: - Add New Daily Record
    func addAttendanceRecord(_ record: AttendanceRecord) {
        attendanceHistory.append(record)
        totalClasses = attendanceHistory.count
        saveAttendance()
    }
}

