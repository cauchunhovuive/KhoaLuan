/**
 * product-images.js — Ảnh sản phẩm dùng cho dữ liệu mẫu (seed).
 *
 * Mỗi sản phẩm có một ảnh riêng, đã tải sẵn vào frontend/public/images/products/
 * nên không phụ thuộc mạng khi demo. Ảnh sinh tự động theo danh mục trước đây đã
 * bị bỏ vì nhiều sản phẩm trùng ảnh và sai chủ đề (ví dụ điện thoại lại hiện ảnh
 * dụng cụ thể thao).
 *
 * Khi thêm sản phẩm mới: thêm file ảnh vào frontend/public/images/products/ và
 * bổ sung slug vào bảng dưới. Sản phẩm chưa có trong bảng sẽ dùng ảnh dự phòng.
 */

const PRODUCT_IMAGES = {
  'ao-so-mi-nam-cong-so': '/images/products/ao-so-mi-nam-cong-so.jpg',
  'bo-dao-nha-bep-5-mon': '/images/products/bo-dao-nha-bep-5-mon.jpg',
  'cap-sac-type-c-2m': '/images/products/cap-sac-type-c-2m.jpg',
  'dam-du-tiec-nu-cao-cap': '/images/products/dam-du-tiec-nu-cao-cap.jpg',
  'dell-xps-15': '/images/products/dell-xps-15.jpg',
  'extra-airpods-pro-2': '/images/products/extra-airpods-pro-2.jpg',
  'extra-ao-khoac-jean-nam': '/images/products/extra-ao-khoac-jean-nam.jpg',
  'extra-ao-thun-nam-cotton': '/images/products/extra-ao-thun-nam-cotton.jpg',
  'extra-apple-watch-s9': '/images/products/extra-apple-watch-s9.jpg',
  'extra-balo-du-lich-60l': '/images/products/extra-balo-du-lich-60l.jpg',
  'extra-balo-thoi-trang-nu': '/images/products/extra-balo-thoi-trang-nu.jpg',
  'extra-balo-van-chuyen-thu-cung': '/images/products/extra-balo-van-chuyen-thu-cung.jpg',
  'extra-ban-lam-viec-thong-minh': '/images/products/extra-ban-lam-viec-thong-minh.jpg',
  'extra-bat-an-cham-cho-cho': '/images/products/extra-bat-an-cham-cho-cho.jpg',
  'extra-bep-tu-doi-am': '/images/products/extra-bep-tu-doi-am.jpg',
  'extra-binh-nuoc-the-thao-1l': '/images/products/extra-binh-nuoc-the-thao-1l.jpg',
  'extra-binh-sua-ppsu': '/images/products/extra-binh-sua-ppsu.jpg',
  'extra-bo-do-tap-gym': '/images/products/extra-bo-do-tap-gym.jpg',
  'extra-bo-noi-chong-dinh': '/images/products/extra-bo-noi-chong-dinh.jpg',
  'extra-bo-quan-ao-so-sinh': '/images/products/extra-bo-quan-ao-so-sinh.jpg',
  'extra-bo-sofa-da-cao-cap': '/images/products/extra-bo-sofa-da-cao-cap.jpg',
  'extra-bo-ta-da-nang': '/images/products/extra-bo-ta-da-nang.jpg',
  'extra-but-may-cao-cap': '/images/products/extra-but-may-cao-cap.jpg',
  'extra-cat-ve-sinh-meo': '/images/products/extra-cat-ve-sinh-meo.jpg',
  'extra-dau-goi-thai-duong': '/images/products/extra-dau-goi-thai-duong.jpg',
  'extra-dau-tam-cho-long-dai': '/images/products/extra-dau-tam-cho-long-dai.jpg',
  'extra-day-nhay-the-thao': '/images/products/extra-day-nhay-the-thao.jpg',
  'extra-den-ban-led-thong-minh': '/images/products/extra-den-ban-led-thong-minh.jpg',
  'extra-den-tha-tran-trang-tri': '/images/products/extra-den-tha-tran-trang-tri.jpg',
  'extra-diu-em-be-thong-minh': '/images/products/extra-diu-em-be-thong-minh.jpg',
  'extra-do-choi-cho-cho': '/images/products/extra-do-choi-cho-cho.jpg',
  'extra-do-choi-lap-rap': '/images/products/extra-do-choi-lap-rap.jpg',
  'extra-do-choi-laser-meo': '/images/products/extra-do-choi-laser-meo.jpg',
  'extra-dong-ho-nam-co': '/images/products/extra-dong-ho-nam-co.jpg',
  'extra-ghe-an-dam': '/images/products/extra-ghe-an-dam.jpg',
  'extra-ghe-ergonomic': '/images/products/extra-ghe-ergonomic.jpg',
  'extra-giuong-ngu-go-tu-nhien': '/images/products/extra-giuong-ngu-go-tu-nhien.jpg',
  'extra-google-pixel-8-pro': '/images/products/extra-google-pixel-8-pro.jpg',
  'extra-jbl-charge-5': '/images/products/extra-jbl-charge-5.jpg',
  'extra-ke-sach-treo-tuong': '/images/products/extra-ke-sach-treo-tuong.jpg',
  'extra-ke-tivi-go-cong-nghiep': '/images/products/extra-ke-tivi-go-cong-nghiep.jpg',
  'extra-kem-chong-nang-anessa': '/images/products/extra-kem-chong-nang-anessa.jpg',
  'extra-kem-duong-am-hada-labo': '/images/products/extra-kem-duong-am-hada-labo.jpg',
  'extra-keychron-k8-pro': '/images/products/extra-keychron-k8-pro.jpg',
  'extra-lg-ultrafine-27-4k': '/images/products/extra-lg-ultrafine-27-4k.jpg',
  'extra-logitech-mx-master-3s': '/images/products/extra-logitech-mx-master-3s.jpg',
  'extra-long-van-chuyen-thu-cung': '/images/products/extra-long-van-chuyen-thu-cung.jpg',
  'extra-macbook-air-m3-15': '/images/products/extra-macbook-air-m3-15.jpg',
  'extra-mat-na-giay-cosrx': '/images/products/extra-mat-na-giay-cosrx.jpg',
  'extra-may-chay-bo-dien': '/images/products/extra-may-chay-bo-dien.jpg',
  'extra-may-dua-vong-tu-dong': '/images/products/extra-may-dua-vong-tu-dong.jpg',
  'extra-may-ep-cham': '/images/products/extra-may-ep-cham.jpg',
  'extra-may-ham-sua': '/images/products/extra-may-ham-sua.jpg',
  'extra-may-loc-khong-khi': '/images/products/extra-may-loc-khong-khi.jpg',
  'extra-may-massage-cam-tay': '/images/products/extra-may-massage-cam-tay.jpg',
  'extra-may-tiet-trung-binh-sua': '/images/products/extra-may-tiet-trung-binh-sua.jpg',
  'extra-nha-ve-sinh-meo': '/images/products/extra-nha-ve-sinh-meo.jpg',
  'extra-nike-air-zoom-pegasus': '/images/products/extra-nike-air-zoom-pegasus.jpg',
  'extra-nuoc-hoa-chanel-no5': '/images/products/extra-nuoc-hoa-chanel-no5.jpg',
  'extra-oppo-find-n3-flip': '/images/products/extra-oppo-find-n3-flip.jpg',
  'extra-phan-phu-innisfree': '/images/products/extra-phan-phu-innisfree.jpg',
  'extra-pin-sac-du-phong': '/images/products/extra-pin-sac-du-phong.jpg',
  'extra-quan-tay-nam-cong-so': '/images/products/extra-quan-tay-nam-cong-so.jpg',
  'extra-robot-hut-bui-lau-nha': '/images/products/extra-robot-hut-bui-lau-nha.jpg',
  'extra-sach-dac-nhan-tam': '/images/products/extra-sach-dac-nhan-tam.jpg',
  'extra-sach-tu-duy-nhanh-cham': '/images/products/extra-sach-tu-duy-nhanh-cham.jpg',
  'extra-sach-vai-cho-be': '/images/products/extra-sach-vai-cho-be.jpg',
  'extra-samsung-galaxy-z-fold5': '/images/products/extra-samsung-galaxy-z-fold5.jpg',
  'extra-serum-vitamin-c': '/images/products/extra-serum-vitamin-c.jpg',
  'extra-set-co-trang-diem': '/images/products/extra-set-co-trang-diem.jpg',
  'extra-so-planner-2024': '/images/products/extra-so-planner-2024.jpg',
  'extra-son-moi-mac-matte': '/images/products/extra-son-moi-mac-matte.jpg',
  'extra-sua-rua-mat-la-roche': '/images/products/extra-sua-rua-mat-la-roche.jpg',
  'extra-surface-pro-10': '/images/products/extra-surface-pro-10.jpg',
  'extra-tay-trang-bioderma': '/images/products/extra-tay-trang-bioderma.jpg',
  'extra-tham-tap-yoga': '/images/products/extra-tham-tap-yoga.jpg',
  'extra-tham-trai-san': '/images/products/extra-tham-trai-san.jpg',
  'extra-thuc-an-cho-royal': '/images/products/extra-thuc-an-cho-royal.jpg',
  'extra-tranh-treo-tuong': '/images/products/extra-tranh-treo-tuong.jpg',
  'extra-tu-quan-ao-4-canh': '/images/products/extra-tu-quan-ao-4-canh.jpg',
  'extra-vay-hoa-nu-dang-dai': '/images/products/extra-vay-hoa-nu-dang-dai.jpg',
  'extra-vong-co-cho-chong-ran': '/images/products/extra-vong-co-cho-chong-ran.jpg',
  'extra-vot-tennis': '/images/products/extra-vot-tennis.jpg',
  'extra-webcam-logitech-c920': '/images/products/extra-webcam-logitech-c920.jpg',
  'extra-xe-dap-the-thao': '/images/products/extra-xe-dap-the-thao.jpg',
  'extra-xe-day-em-be': '/images/products/extra-xe-day-em-be.jpg',
  'giay-the-thao-nam': '/images/products/giay-the-thao-nam.jpg',
  'ipad-air-m2-11': '/images/products/ipad-air-m2-11.jpg',
  'iphone-15-pro-max-256gb': '/images/products/iphone-15-pro-max-256gb.jpg',
  'lenovo-thinkpad-x1-carbon': '/images/products/lenovo-thinkpad-x1-carbon.jpg',
  'macbook-pro-m3-pro-14': '/images/products/macbook-pro-m3-pro-14.jpg',
  'may-hut-bui-thong-minh': '/images/products/may-hut-bui-thong-minh.jpg',
  'may-pha-ca-phe-tu-dong': '/images/products/may-pha-ca-phe-tu-dong.jpg',
  'noi-chien-khong-dau-55l': '/images/products/noi-chien-khong-dau-55l.jpg',
  'op-lung-silicon-iphone-15': '/images/products/op-lung-silicon-iphone-15.jpg',
  'sach-atomic-habits': '/images/products/sach-atomic-habits.jpg',
  'sach-nha-gia-kim': '/images/products/sach-nha-gia-kim.jpg',
  'samsung-galaxy-s24-ultra': '/images/products/samsung-galaxy-s24-ultra.jpg',
  'so-tay-bia-da-a5': '/images/products/so-tay-bia-da-a5.jpg',
  'tui-xach-nu-thoi-trang': '/images/products/tui-xach-nu-thoi-trang.jpg',
  'xiaomi-14-pro': '/images/products/xiaomi-14-pro.jpg',
};

const FALLBACK_IMAGE = '/images/products/placeholder.svg';

/**
 * Lấy đường dẫn ảnh của một sản phẩm.
 * @param {string} slug — slug sản phẩm
 * @returns {string} — đường dẫn ảnh tĩnh (tương đối với frontend)
 */
function getProductImage(slug) {
  return PRODUCT_IMAGES[slug] || FALLBACK_IMAGE;
}

/**
 * Lấy nhiều ảnh cho một sản phẩm (hiện chỉ có 1 ảnh/ sản phẩm).
 * @param {string} slug
 * @param {number} count
 * @returns {string[]}
 */
function getProductImages(slug) {
  return [getProductImage(slug)];
}

module.exports = { PRODUCT_IMAGES, FALLBACK_IMAGE, getProductImage, getProductImages };
