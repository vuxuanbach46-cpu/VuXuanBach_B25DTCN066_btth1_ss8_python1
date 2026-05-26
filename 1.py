user_name = ''

while True : 
  print("""\n+=============================================+
|       HỆ THÔNG QUAN LÝ NỘI DUNG TIKTOK      |
+=============================================+
|1. Nhập và phân tích thông tin video         |
|2. Chuân hóa tên tài khoản                   |
|3. Kiem tra tính hợp lệ của hashtag          |
|4. Tìm kiểm và thay thê từ khóa trong mô tả  |
|5. Thoát chương trình                        |
+=============================================+""")
  
  while True :
    choice = input('\n ->Nhập lựa chọn của bạn(1-5): ')
    if choice.strip() == '' :
      print("Không được để trông")
      continue
    
    try :
      choice = int(choice)
    except ValueError :
      print('Phải nhập định dạng số nguyên!!')
      continue
    
    break
  
  match choice :
    case 1 :
      while True :
        user_name = input('-> Nhập tên tải khoản người đăng video: ')
        if user_name.strip() == '' :
          print("Tên tài khoản không được để trống")
          continue
        break
      
      title = input("-> Tiêu đề video: ")
      describe = input('-> Nhập mô tả video: ')
      list_hashtag = input('-> Nhập danh sách hashtag cách bởi dấu ,: ')
      
      user_name = user_name.strip()
      title = title.strip().title()
      describe = describe.strip()
      len_describe = len(describe)
      list_hashtags = list_hashtag.split(",")
      quantity_hashtag = len(list_hashtags)
      describe_lower = describe.lower()
      describe_upper = describe.upper()
      
      print('======= THÔNG TIN VIDEO ĐÃ ĐƯỢC PHÂN TÍCH =======')
      print(f'Tên : {user_name}')
      print(f'Tiêu để : {title}')
      print(f'Mô tả : {describe}')
      print(f'Số ký tự mô tả : {len_describe}')
      print(f'Số lượng hashtag : {quantity_hashtag}')
      print(f'Mô tả chữ thường : {describe_lower}')
      print(f'Mô tả chữ hoa : {describe_upper}')
            
    case 2 :
      if user_name == '' :
        print("Chưa nhập tên")
        continue
      
      print(f'Tên tài khoản ban đầu: {user_name}')
      user_name_last = '@' + user_name.lower().strip()
      print(f'Tên tài khoản sau khi được chuẩn hóa là: {user_name_last}')
    case 3 :
      if user_name == "" :
        print("Hashtag chưa được nhập , chọn chức năng 1 để nhập !!")
        continue
      while True :
        one_hashtag = input('-> Nhập 1 hashtag mới: ').strip()
        if len(one_hashtag) == 0 :
          print("Không đc để trống !!")
          continue
        elif one_hashtag[0] != '#' :
          print("Kí tự ban đầu phải là # ")
          continue
        elif len(one_hashtag) <= 2 :
          print("Phải chứa ít nhất 2 ký tự")
          continue
        elif any(char.isspace() for char in one_hashtag) :
          print("Không được chứa khoảng trắng")
          continue
        elif not all(char.isalnum() or char == "_" for char in one_hashtag[1:]) :
          print("Chứa từ khóa không hợp lệ")
          continue
        
        # all tất cả đều true thì all true 
        else :
          print('hashtag hợp lê')
          list_hashtag = list_hashtag + ' ,' + one_hashtag
          print(list_hashtag)
          break 
        
      # Nếu muốn xet điều kiện ở vòng for thì viết điều kiện trước sau đó
    case 4 :
      if user_name == '' :
        print("Vui lòng chọn chức năng 1 để nhập mô tả video : ")
        continue
      
      search = input("Nhập từ khóa cần tìm: ")
      if search in describe :
        count = describe.count(search)  
        print(f'Số lần xuất hiện của {search} là: {count}')
        replay_char = input("Nhập từ khóa thay thế: ")
        describe = describe.replace(search , replay_char)
        print(f'Mô tả sau khi thay thế là: {describe}')

        break
      else :
        print("Từ khóa cần tìm k tồn tại trong mô tả")
        break
    case 5 :
      print('Thoát chương trình !!!')
      break
    case _ :
      print("\n   LỰA CHỌN KHÔNG HỢP LÊ !!")
      continue
    