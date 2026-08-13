import bcrypt


def hash_password(password: str) -> str:
    """
    Băm mật khẩu sử dụng Bcrypt với Salt tự động sinh ra.
    """
    password_bytes = password.encode('utf-8')

    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)

    return hashed_bytes.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Kiểm tra mật khẩu nhập vào có khớp với chuỗi đã băm hay không.
    """
    plain_bytes = plain_password.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')

    return bcrypt.checkpw(plain_bytes, hashed_bytes)


if __name__ == "__main__":
    password = "Rikkei@123"

    hashed_password = hash_password(password)

    print(hashed_password)
    print(verify_password("Rikkei@123", hashed_password))
    print(verify_password("Rikkei@456", hashed_password))

"""
Vì sao không nên lưu mật khẩu trực tiếp vào database?
=> Nếu db bị lộ, mật khẩu người dùng bị lộ theo, dễ bị chiếm tài khoản 

Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai chuỗi hash khác nhau?
=> Bcrypt sinh salt ngẫu nhiên mỗi lần băm, salt được ghép vào mật khẩu trước khi băm => đầu vào khác nhau => hash khác nhau

Salt có tác dụng gì trong việc chống Rainbow Table?
=> Salt khiến mỗi hash gắn với một salt riêng hacker không thể dùng chung một bảng tra cứu cho nhiều tài khoản

"""
