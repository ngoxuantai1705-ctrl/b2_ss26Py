'''
Chặn lỗi từ "cửa ngõ": Thay vì để một lỗi thiết kế (lập trình viên quên viết code) "lẻn" vào sâu trong hệ thống và phát nổ khi người dùng đang trải nghiệm, ABC giúp hệ thống từ chối tạo ra các thực thể lỗi ngay khi vừa khởi động.

Bảo vệ hệ thống & Tiết kiệm chi phí: Giúp lập trình viên phát hiện lỗi ngay trong quá trình viết code hoặc chạy Unit Test, tránh việc phát tán lỗi lên môi trường Production (máy chủ thật), từ đó bảo vệ trải nghiệm của người chơi một cách tuyệt đối.'''

from abc import ABC, abstractmethod

# --- (1) LỚP CHA: KHUÔN MẪU TƯỚNG TRỪU TƯỢNG ---
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        """Phương thức trừu tượng: Ép buộc tất cả các lớp con phải ghi đè"""
        pass

# --- (2) LỚP CON 1: PHÁP SƯ ---
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# --- (3) LỚP CON 2: SÁT THỦ (ĐÃ SỬA LỖI THIẾT KẾ) ---
class Assassin(Hero):
    # Đã đổi tên từ stealth_kill thành use_ultimate theo đúng khuôn mẫu
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# --- KỊCH BẢN CHẠY HỆ THỐNG SAU KHI FIX ---
print("--- LOADING TRẬN ĐẤU ---")
# Khởi tạo các tướng thành công vì tất cả đã tuân thủ abstract class
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism) hoạt động hoàn hảo và mượt mà
for hero in team_heroes:
    hero.use_ultimate()
