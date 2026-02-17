# Python Notices
## Colourful messages for your terminal/console window output.

![Screenshot of example terminal window messages in colours of grey, light blue, yellow, and red, with titles highlighted](https://github.com/jmeel14/notices/blob/main/examples.webp?raw=true)

A simple implementation of console errors in Python - likely not functional on all OS's, and also probably inefficient. 

**It now features customizable titles and colours.**
![Screenshot of example customized terminal window message with purple background](https://github.com/jmeel14/notices/blob/main/custom_example.webp?raw=true)

## How to use
1. Create an enumeration `dict` for all of your message types OR skip this step to use the inbuilt dict `NOTICE_LIST`.
2. Create a `Notice` object OR skip this step to use the inbuilt notices `generic`, `success`, `info`, `warn`, and `critical`.
   A Notice object requires the following arguments:
```
     <string name>,
     <dict titles>{
       <string mini>,       Text you want for the small format of the title.
       <string full>        Text you want for the full title.
     },
     <dict colours>{
       <string titles>,    ANSI escape colour ID   Note: This assumes the titles to be white text.
       <string body>       ANSI escape colour ID   Note: This also assumes the body text to be white.
     },
     <dict enum>           Enumeration that you want to store your newly created Notice objects in.
```
4. Call the module's `gen_ntc` function, which will invoke the `hydrate` method for the chosen notice with appropriate formatting.
   Simply call `notice.gen_ntc` with the following arguments:       Note: The `NOTICE_LIST` dict must be populated prior to attempting to call this function
```
     <string ntc_class>,    The type of notice you want to display in your terminal, chosen from the `NOTICE_LIST` dict.
     <string ntc_form>,     What format you want your notice to display in, whether `mini` or `full`.
     <string ntc_message>   The message you want to display (remember, titles are defined when you create your notices.
```
