class SmartDevice:
    
    brand = "HomeTech"
   
    def __init__(self,device_name:str,power_status:bool):
       
       self.device_name = device_name
       self.power_status = power_status
       self.brand = "CustomBrand"
       
    def get_status(self):
        
        if self.power_status == True:
            power_status = 'ON'
            
            return f"{self.device_name} is {power_status} - {self.brand}"
            
        elif self.power_status == False:
            power_status = "OFF"
            return f"{self.device_name} is {power_status} - {self.brand}"
        
        
        
       
        
        
        