#!/usr/bin/env python
# coding: utf-8

# In[17]:


import pandas as pd 
from pytrends.request import TrendReq
import matplotlib .pyplot as plt
import seaborn as sns 
import plotly .express as px


# PyTrends Setup and keyword Define 

# In[18]:


pytrends = TrendReq(hl= 'en-US', tz=360)
keyword = "DBMS"


# Data Request 

# In[19]:


pytrends.build_payload([keyword],cat=0,timeframe='today 12-m', geo='', gprop='')


# COUNTRY-WISE INTEREST

# In[20]:


region_data = pytrends.interest_by_region()
region_data = region_data.sort_values(by=keyword,ascending=False).head(15)


# BAR PLOT (TOP COUNRTY)

# In[21]:


plt.figure(figsize=(10,6))
sns.barplot(x=region_data[keyword], y=region_data.index,palette='Blues_d')
plt.title (f"Top Countries Searching '{keyword}'")
plt.xlabel("Interest")
plt.ylabel("Country")
plt.show()


# In[ ]:





# WORD MAP PLOT

# In[ ]:





# In[22]:


region_data = region_data.reset_index()
fig = px.choropleth(region_data,
                    locations='geoName',
                    locationmode='country names',
                    color=keyword,
                    title=f"Search Interest for '{keyword}' by Country",
                    color_continuous_scale='Blues')
fig.show()


# TIME WISE INTEREST 

# In[23]:


time_df = pytrends.interest_over_time()


# Line Plot

# In[24]:


plt.figure(figsize=(12,6))
plt.plot(time_df.index, time_df[keyword],marker='o',color='purple')
plt.title(f"search Interest Over Time for '{keyword}'")
plt.xlabel("Date")
plt.ylabel("Interest")
plt.grid(True)
plt.xticks(rotation=45)


# In[ ]:





# Multiple keyword compare 

# In[ ]:





# Comparison Plot(Line Plot of All 3 Keyword

# In[25]:


kw_list = ["cloud computing", "data science", "machine learning"]
pytrends.build_payload(kw_list, cat=0, timeframe='today 12-m', geo='', gprop='')
compare_df = pytrends.interest_over_time()
plt.figure(figsize=(12,6))
for kw in kw_list:
    plt.plot(compare_df.index, compare_df[kw], label=kw)
plt.title("Keyword Comparison over time")
plt.legend()
plt.show()


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




