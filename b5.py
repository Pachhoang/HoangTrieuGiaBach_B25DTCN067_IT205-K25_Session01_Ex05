print('=' * 55)
print('     KIOSK KHAI BÁO Y TẾ - BỆNH VIỆN SỨC KHỎE VÀNG')
print('=' * 55)
print('Vui lòng nhập đầy đủ thông tin bên dưới:\n')

full_name       = input('Họ và tên bệnh nhân        : ')
patient_id      = input('Mã bệnh nhân               : ')
temperature_raw = input('Nhiệt độ cơ thể (°C)       : ')
heart_rate_raw  = input('Nhịp tim (lần/phút)        : ')
body_weight_raw = input('Cân nặng (kg)              : ')

full_name  = full_name.strip().title()
patient_id = patient_id.strip().upper()

try:
    temperature = float(temperature_raw.strip())  # str -> float
    heart_rate  = int(heart_rate_raw.strip())     # str -> int
    body_weight = float(body_weight_raw.strip())  # str -> float
except ValueError:
    print('\n[LỖI] Dữ liệu sinh hiệu không hợp lệ. Vui lòng nhập lại số đúng định dạng.')
    exit()

print('\n' + '=' * 55)
print('          PHIẾU KHÁM BỆNH ĐIỆN TỬ')
print('=' * 55)
print(f'  Họ và tên   : {full_name}')
print(f'  Mã bệnh nhân: {patient_id}')
print('-' * 55)
print(f'  Nhiệt độ    : {temperature} °C')
print(f'  Nhịp tim    : {heart_rate} lần/phút')
print(f'  Cân nặng    : {body_weight} kg')
print('=' * 55)
print(' Khai báo thành công. Vui lòng chờ được gọi số.')
print('=' * 55)

print('\n--- LOG HỆ THỐNG ---')
print(f'full_name   = {full_name!r:<25} | type: {type(full_name).__name__}')
print(f'patient_id  = {patient_id!r:<25} | type: {type(patient_id).__name__}')
print(f'temperature = {temperature!r:<25} | type: {type(temperature).__name__}')
print(f'heart_rate  = {heart_rate!r:<25} | type: {type(heart_rate).__name__}')
print(f'body_weight = {body_weight!r:<25} | type: {type(body_weight).__name__}')
print('--------------------')