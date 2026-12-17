from django.db import models
from django.core.validators import FileExtensionValidator

class Author(models.Model):
    name=models.CharField(max_length=100,verbose_name='نام')
    family=models.CharField(max_length=100,verbose_name='نام خانوادگی')
    education=models.CharField(max_length=200,verbose_name='تحصیلات')
    job_title=models.CharField(max_length=200,verbose_name='عنوان شغلی')
    email=models.EmailField(max_length=200,verbose_name='آدرس ایمیل')
    slug=models.SlugField(max_length=100,)
    mobile=models.CharField(max_length=11,verbose_name='شماره موبایل')
    status=models.BooleanField(default=False,verbose_name='وضعیت فعال/غیرفعال')

    def __str__(self):
        return f'{self.name}\t{self.family}\t{self.education}\t{self.job_title}\t{self.mobile}\t'
    class Meta:
        verbose_name='نوسنده'
        verbose_name_plural='نویسندگان'
# -----------------------------------------------------------------------------------------
class BlogGroup(models.Model):
    CHOICES=[
        ('1','پژوهشی'),
        ('2','آموزشی'),
        ('3','مروری'),
    ]
    title_group=models.CharField(max_length=100,choices=CHOICES)
    def __str__(self):
        return self.title_group
    class Meta:
        verbose_name='گروه مقاله'
        verbose_name_plural='گروه های مقاله'
# -------------------------------------------------------------------------------------------
from django.utils import timezone

class Blog(models.Model):
    blog_group=models.ForeignKey(BlogGroup,on_delete=models.CASCADE,verbose_name='گروه مقاله')
    title=models.CharField(max_length=200,verbose_name='عنوان مقاله')
    image=models.ImageField(upload_to='images/')
    author=models.ManyToManyField(Author,verbose_name='نویسنده')
    slug=models.SlugField(max_length=100,)
    short_text=models.CharField(max_length=500,verbose_name='متن کوتاه')
    text=models.TextField(verbose_name='متن چکیده مقاله')
    keywords=models.CharField(max_length=300,help_text='کلمات کلیدی راباکاماازهم جداکنید',verbose_name='کلمات کلیدی')
    pdf_file_text=models.TextField(verbose_name="متن اصلی")
    create_at=models.DateField(auto_now_add=True,verbose_name='تاریخ ثبت')
    published_at=models.DateField(default=timezone.now,verbose_name='تاریخ انتشار')
    updated_at=models.DateField(auto_now=True,verbose_name='تاریخ بروزرسانی')
    status=models.BooleanField(default=False,verbose_name='وضعیت فعال/غیرفعال')
    views_count=models.PositiveIntegerField(default=0,verbose_name='تعدادبازدید')

    def __str__(self):
        return f'{self.title}\t{self.short_text}\t{self.text}\t{self.create_at}\t{self.status}\t'
    class Meta:
        verbose_name='مقاله'
        verbose_name_plural='مقاله ها'
# -----------------------------------------------------------------------------------------
class BlogGallery(models.Model):
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,verbose_name='مقاله')
    image_name=models.CharField(max_length=100,verbose_name='نام عکس')

    def __str__(self):
        return self.image_name
    class Meta:
        verbose_name='گالری تصویر'
        verbose_name_plural='گالری تصاویر'
    

