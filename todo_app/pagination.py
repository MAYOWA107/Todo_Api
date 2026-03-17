from rest_framework.pagination import PageNumberPagination


class TodoPagination(PageNumberPagination):
    page_size = 5  # This is shows the number of item per page
    page_size_query_param = "page_size"  # allow user to change page_size
    max_page_size = 15  # This will limit the max number of pages.
