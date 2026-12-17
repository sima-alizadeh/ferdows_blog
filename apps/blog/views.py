from django.shortcuts import render,get_object_or_404
from django.http import FileResponse,HttpResponseNotFound
from .models import *
from django.core.files.storage import FileSystemStorage
import os
from django.conf import settings
from django.core.paginator import Paginator

# def download_blog_pdf(request, blog_id):
#   blog = get_object_or_404(Blog, pk=blog_id)
#   if not blog.pdf_file_text:
#       return HttpResponseNotFound("File not found")

#   fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "pdf_files"))
#   file_name = os.path.basename(blog.pdf_file_text.name)

#   if fs.exists(file_name):
#       with fs.open(file_name, "rb") as pdf:
#         response = HttpResponse(pdf.read(), content_type="application/pdf")
#         response["Content-Disposition"] = f'attachment; filename="{file_name}"'
#         return response

#   return HttpResponseNotFound("فایلی پیدانشد")


def download_blog_pdf(request,blog_id):
   pdf_files={
      1:'article_1.pdf',
      2:'article_2.pdf'
   }
   select_file=pdf_files.get(blog_id)
   if not select_file:
      return HttpResponseNotFound('فایلی پیدانشد')
   fs=FileSystemStorage()
   file_name=f"pdf_files/{select_file}"
   if fs.exists(file_name):
      pdf=fs.open(file_name,"rb")
      response=FileResponse(pdf,content_type="application/pdf")
      response['Content-Disposition']='attachment; filename="{select_file}"'
      return response
   else:
      return HttpResponseNotFound('فایلی پیدانشد')



def blog_list(request):
   blog=Blog.objects.all().order_by('title')
   return render(request,'blog/list.html',{'blog':blog})

def blog_detail(request,blog_id):
   blog=get_object_or_404(Blog,pk=blog_id)
   pager=Paginator(blog.pdf_file_text.splitlines(),3)
   page_obj=pager.get_page(request.GET.get('page'))
   return render(request,'blog/detail.html',{"blog":blog ,"page_obj":page_obj})





