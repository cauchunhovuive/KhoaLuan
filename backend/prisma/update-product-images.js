require('dotenv').config({ path: require('path').join(__dirname, '..', '.env') });

const { PrismaClient } = require('@prisma/client');
const { PRODUCT_IMAGES } = require('./product-images');

const prisma = new PrismaClient();

/**
 * Gán lại ảnh cho các sản phẩm đã có trong DB (seed cũ dùng ảnh sinh tự động
 * theo danh mục nên nhiều sản phẩm trùng ảnh và sai chủ đề).
 */
async function main() {
  const products = await prisma.product.findMany({ select: { id: true, slug: true, images: true } });
  let updated = 0;
  let skipped = 0;

  for (const product of products) {
    const image = PRODUCT_IMAGES[product.slug];
    if (!image) {
      skipped++;
      continue;
    }
    if (product.images.length === 1 && product.images[0] === image) continue;
    await prisma.product.update({ where: { id: product.id }, data: { images: [image] } });
    updated++;
  }

  console.log(`Đã cập nhật ${updated}/${products.length} sản phẩm, bỏ qua ${skipped} sản phẩm chưa có ảnh.`);
}

main()
  .catch((error) => {
    console.error(error);
    process.exit(1);
  })
  .finally(() => prisma.$disconnect());
