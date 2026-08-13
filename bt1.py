from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


if __name__ == "__main__":
    password = "Rikkei@123"
    hashed_password = hash_password(password)
    print(hashed_password)
    print(verify_password("Rikkei@123", hashed_password))
    print(verify_password("Rikkei@456", hashed_password))


# Vì sao không nên lưu mật khẩu trực tiếp vào database?
# => Nếu db bị lộ, mật khẩu người dùng bị lộ theo, dễ bị chiếm tài khoản

# Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai chuỗi hash khác nhau?
# => Bcrypt sinh salt ngẫu nhiên mỗi lần băm, salt được ghép vào mật khẩu trước khi băm => đầu vào khác nhau => hash khác nhau

# Salt có tác dụng gì trong việc chống Rainbow Table?
# => Salt khiến mỗi hash gắn với một salt riêng hacker không thể dùng chung một bảng tra cứu cho nhiều tài khoản
