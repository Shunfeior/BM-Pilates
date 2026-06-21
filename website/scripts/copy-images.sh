#!/bin/bash
# 从 design/图片素材/ 复制图片到 public/images/ 的脚本
# 用法: bash scripts/copy-images.sh

set -e

DESIGN_DIR="../design/图片素材"
PUBLIC_DIR="../public/images"

echo "📋 Copying image assets from design to public/images/..."

# 创建目标目录
mkdir -p "$PUBLIC_DIR/hero"
mkdir -p "$PUBLIC_DIR/courses"
mkdir -p "$PUBLIC_DIR/instructors"
mkdir -p "$PUBLIC_DIR/culture"
mkdir -p "$PUBLIC_DIR/icons"
mkdir -p "$PUBLIC_DIR/og"

# Hero 背景图
cp "$DESIGN_DIR/Hero背景图.jpeg" "$PUBLIC_DIR/hero/hero-bg.jpeg"
cp "$DESIGN_DIR/Hero区背景图.png" "$PUBLIC_DIR/hero/hero-bg-alt.png"

# 课程图片
cp "$DESIGN_DIR/孕产课.jpg" "$PUBLIC_DIR/courses/pregnancy.jpg"
cp "$DESIGN_DIR/康复课.jpg" "$PUBLIC_DIR/courses/rehabilitation.jpg"
cp "$DESIGN_DIR/核心激活课.jpg" "$PUBLIC_DIR/courses/core-activation.jpg"
cp "$DESIGN_DIR/私教课.jpg" "$PUBLIC_DIR/courses/private.jpg"
cp "$DESIGN_DIR/46c4170112d5e7a3104fa20a1b78ec58.jpg" "$PUBLIC_DIR/courses/assessment.jpg"
cp "$DESIGN_DIR/563eb3ddcdf3fde0c8b1c1a37c8671e7.jpg" "$PUBLIC_DIR/courses/reformer.jpg"
cp "$DESIGN_DIR/8308d79c6c4b08fbef244661daea9f15.jpg" "$PUBLIC_DIR/courses/visceral-fascia.jpg"
cp "$DESIGN_DIR/a0423fc50164c4af8913dac8d915d7cd.jpg" "$PUBLIC_DIR/courses/craniosacral.jpg"

# 导师照片
cp "$DESIGN_DIR/教练1.jpeg" "$PUBLIC_DIR/instructors/instructor-1.jpeg"
cp "$DESIGN_DIR/教练1-1.jpeg" "$PUBLIC_DIR/instructors/instructor-1-portrait.jpeg"
cp "$DESIGN_DIR/教练2.jpeg" "$PUBLIC_DIR/instructors/instructor-2.jpeg"
cp "$DESIGN_DIR/教练2-1.jpg" "$PUBLIC_DIR/instructors/instructor-2-portrait.jpg"
cp "$DESIGN_DIR/教练3.jpeg" "$PUBLIC_DIR/instructors/instructor-3.jpeg"
cp "$DESIGN_DIR/教练3-1.jpeg" "$PUBLIC_DIR/instructors/instructor-3-portrait.jpeg"

# 文化影响区背景图
cp "$DESIGN_DIR/文化影响区背景图.png" "$PUBLIC_DIR/culture/culture-bg.png"

# 社交媒体图标
cp "$DESIGN_DIR/footer-icons/"*.svg "$PUBLIC_DIR/icons/"

echo "✅ All images copied successfully!"
echo "📁 Image structure:"
ls -R "$PUBLIC_DIR"
