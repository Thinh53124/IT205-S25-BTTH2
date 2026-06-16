"""
PHÂN TÍCH GIẢI PHÁP

1. Thiết kế Class

- Sử dụng Name Mangling:
    __password
    __plan

  Hai thuộc tính này được khai báo private để tránh việc
  truy cập hoặc chỉnh sửa trực tiếp từ bên ngoài.

- password:
    + @property trả về "********"
    + @password.setter kiểm tra độ dài >= 6 ký tự
    + Nếu không hợp lệ:
      raise ValueError("Password is too short")

- plan:
    + Chỉ có @property
    + Không có setter
    + Chỉ được thay đổi thông qua method upgrade_plan()

2. Phân biệt Method

- @staticmethod validate_email()
    + Không sử dụng self hoặc cls.
    + Chỉ kiểm tra dữ liệu email.
    + Có thể gọi:
      NetflixAccount.validate_email(email)

- @classmethod update_max_profiles()
    + Thay đổi Class Attribute max_profiles.
    + Khi giá trị này thay đổi, tất cả các instance hiện có
      đều tự động sử dụng giới hạn mới vì chúng cùng tham
      chiếu tới thuộc tính của lớp.
"""


class NetflixAccount:
    """
    Netflix Account Management System
    """

    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    # ==================================================
    # @property: Hide password when displaying
    # ==================================================
    @property
    def password(self):
        return "********"

    # ==================================================
    # @password.setter: Validate password length
    # ==================================================
    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    # ==================================================
    # Read-only property for subscription plan
    # ==================================================
    @property
    def plan(self):
        return self.__plan

    # ==================================================
    # Static Method: Validate email format
    # ==================================================
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    # ==================================================
    # Class Method: Update global profile limit
    # ==================================================
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    # ==================================================
    # Add profile
    # ==================================================
    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(
                "Đã đạt giới hạn số lượng Profile "
                "trên tài khoản này"
            )
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công!")

    # ==================================================
    # Upgrade subscription plan
    # ==================================================
    def upgrade_plan(self, new_plan):
        valid_plans = [
            "Basic",
            "Standard",
            "Premium"
        ]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ!")
            return

        self.__plan = new_plan
        print(
            f"Nâng cấp gói cước thành công: "
            f"{self.__plan}"
        )

    # ==================================================
    # Display account information
    # ==================================================
    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")

        if self.profiles:
            print(
                "Danh sách Profile:",
                ", ".join(self.profiles)
            )
        else:
            print("Danh sách Profile: Chưa có")


# ======================================================
# Main Program
# ======================================================

current_account = None

while True:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")

    choice = input("Chọn chức năng (1-6): ")

    # ==================================================
    # Register Account
    # ==================================================
    if choice == "1":
        print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")

        email = input("Nhập email: ")

        if not NetflixAccount.validate_email(email):
            print(
                "Email không hợp lệ, "
                "vui lòng chứa ký tự '@' và '.'"
            )
            continue

        while True:
            password = input("Nhập mật khẩu: ")

            try:
                account = NetflixAccount(email)
                account.password = password

                current_account = account

                print(
                    "\nĐăng ký tài khoản thành công!"
                )
                break

            except ValueError as error:
                print(error)

    # ==================================================
    # View Account
    # ==================================================
    elif choice == "2":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        current_account.display_info()

    # ==================================================
    # Add Profile
    # ==================================================
    elif choice == "3":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        print("\n--- THÊM PROFILE ---")

        profile_name = input(
            "Nhập tên Profile mới: "
        )

        current_account.add_profile(profile_name)

    # ==================================================
    # Upgrade Plan
    # ==================================================
    elif choice == "4":
        if current_account is None:
            print(
                "Vui lòng đăng ký tài khoản trước "
                "(Chức năng 1)"
            )
            continue

        print("\n--- NÂNG CẤP GÓI CƯỚC ---")
        print("Basic")
        print("Standard")
        print("Premium")

        new_plan = input(
            "Nhập gói cước mới: "
        )

        current_account.upgrade_plan(new_plan)

    # ==================================================
    # Update Netflix Policy
    # ==================================================
    elif choice == "5":
        print(
            "\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---"
        )

        try:
            new_limit = int(
                input(
                    "Nhập số Profile tối đa mới: "
                )
            )

            if new_limit <= 0:
                print(
                    "Giới hạn phải lớn hơn 0"
                )
                continue

            NetflixAccount.update_max_profiles(
                new_limit
            )

            print(
                f"Đã cập nhật giới hạn Profile "
                f"toàn hệ thống thành "
                f"{NetflixAccount.max_profiles}"
            )

        except ValueError:
            print("Dữ liệu không hợp lệ!")

    # ==================================================
    # Exit
    # ==================================================
    elif choice == "6":
        print(
            "\nCảm ơn bạn đã sử dụng "
            "Netflix Account Manager!"
        )
        break

    else:
        print("Vui lòng chọn từ 1 đến 6.")
