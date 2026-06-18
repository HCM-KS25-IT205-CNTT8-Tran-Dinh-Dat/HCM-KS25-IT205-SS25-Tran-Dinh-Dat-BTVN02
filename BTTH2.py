class NetflixAccount:
    """
    Netflix Account System using OOP principles:
    - Encapsulation (private attributes)
    - Property decorators
    - Class & static methods
    """

    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email

        # Name mangling (private attributes)
        self.__password = None
        self.__plan = "Basic"

        self.profiles = []

    # ---------------- PASSWORD PROPERTY ----------------
    @property
    def password(self):
        """
        Getter for password.
        Returns masked password for security.
        """
        return "********"

    @password.setter
    def password(self, new_password: str):
        """
        Setter validates password length.
        Raises ValueError if invalid.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    # ---------------- PLAN PROPERTY (READ ONLY) ----------------
    @property
    def plan(self):
        """
        Read-only plan (cannot be modified directly).
        """
        return self.__plan

    # ---------------- STATIC METHOD ----------------
    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validate email format.
        Must contain '@' and '.'
        """
        return "@" in email and "." in email

    # ---------------- CLASS METHOD ----------------
    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """
        Update global profile limit for all accounts.
        """
        if new_limit <= 0:
            print("Invalid profile limit")
            return

        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")

    # ---------------- INSTANCE METHODS ----------------
    def add_profile(self, profile_name: str):
        """
        Add new profile if under limit.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm profile: {profile_name}")

    def upgrade_plan(self, new_plan: str):
        """
        Upgrade subscription plan.
        Only allows Basic, Standard, Premium.
        """
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói: {new_plan}")

    def display_info(self):
        """
        Display account information securely.
        """
        print("\n--- NETFLIX ACCOUNT INFO ---")
        print(f"Platform: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Plan: {self.__plan}")
        print(f"Profiles: {self.profiles}")


# ================= CLI SYSTEM =================
def main():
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

        # -------- EXIT --------
        if choice == "6":
            print("Thoát chương trình. Goodbye!")
            break

        # -------- REGISTER --------
        if choice == "1":
            email = input("Nhập email: ")

            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue

            account = NetflixAccount(email)

            while True:
                try:
                    password = input("Nhập mật khẩu: ")
                    account.password = password
                    break
                except ValueError as e:
                    print(e)

            current_account = account
            print("Đăng ký tài khoản thành công!")

        # -------- CHECK LOGIN --------
        elif choice in ["2", "3", "4"] and current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        # -------- VIEW INFO --------
        elif choice == "2":
            current_account.display_info()

        # -------- ADD PROFILE --------
        elif choice == "3":
            profile_name = input("Nhập tên Profile mới: ")
            current_account.add_profile(profile_name)

        # -------- UPGRADE PLAN --------
        elif choice == "4":
            print("Gói cước: Basic, Standard, Premium")
            new_plan = input("Chọn gói: ")
            current_account.upgrade_plan(new_plan)

        # -------- ADMIN POLICY --------
        elif choice == "5":
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới: "))
                NetflixAccount.update_max_profiles(new_limit)
            except ValueError:
                print("Giá trị không hợp lệ")

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()