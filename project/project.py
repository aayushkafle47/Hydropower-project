def main():
    months = [
        'January', 'February', 'March', 'April',
        'May', 'June', 'July', 'August',
        'September', 'October', 'November', 'December']

    print('Input all data in SI unit')
    head= get_head()
    design_dis = get_design_dis()
    eff = get_eff()
    flow_list=get_monthly_flow(months)
    time=get_time()
    sorted_flow, sorted_time=get_sorted_list(flow_list,time,design_dis)
    energy,power=get_energy_power(sorted_flow,sorted_time,design_dis,head,eff)
    firm_energy=min(power)*365*24/1000
    total_energy=sum(energy)
    secondary_energy=total_energy-firm_energy
    sep = '-' * 120
    print('HYDROPOWER ENERGY ESTIMATOR TOOL')
    print(sep)
    print(f'\n  Head              : {head} m')
    print(f'  Design Discharge  : {design_dis} m3/s')
    print(f'  Efficiency        : {eff :.1f}%')
    print(sep)
    print(f" {'Month':<20} {'Discharge(m3/s)':<20} {'Discharge in descending':<25} {'% of Time':<20} {'Power(MW)':<20} {'Energy(GWh)'}")
    print(sep)

    for i in range(len(sorted_flow)):

         if sorted_flow[i]==design_dis and design_dis not in flow_list:
            print(f"{' ':<20}{' ':<20} {sorted_flow[i]:<25.2f} {sorted_time[i]:<20.2f} {power[i]:<20.3f} {energy[i]:.3f}")
         else:
            if sorted_flow[i]>design_dis:
                j=i
            else:
                if design_dis in flow_list: j=i
                else: j=i-1
            print(f" {months[j]:<20} {flow_list[j]:<20.2f} {sorted_flow[i]:<25.2f} {sorted_time[i]:<20.2f} {power[i]:<20.3f} {energy[i]:.3f}")


    print(sep)
    print(f'Firm Energy={firm_energy:.3f}GWh')
    print(f'Total Energy={total_energy:.3f}GWh')
    print(f'Secondary Energy={secondary_energy:.3f}GWh')
    print(sep)






def get_head():
    while True:
        try:
            val=float(input('Available Head (m): '))
            if val<=0:
                print('Number must be greater than 0')
                continue
            return val
        except ValueError:
            print('Please enter a number')

def get_design_dis():
    while True:
        try:
            val=float(input('Design Discharge capacity (m3/s): '))
            if val<=0:
                print('Number must be greater than 0')
                continue
            return val
        except ValueError:
            print('Please enter a number')

def get_eff():
    while True:
        try:
            val=float(input('Overall Efficiency of Plant (%): ').strip('%'))
            if not 0<val<=100:
                print('Efficiency must be between 0 and 100')
                continue
            return val
        except ValueError:
            print('Please enter a number')

def get_monthly_flow(prompt):
    data_list =[]
    for month in prompt:
        while True:
            try:
                q = float(input(f'{month}: '))
                if q < 0:
                    print("The discharge can't be negative")
                    continue
                else:
                    data_list.append(q)
                    break
            except ValueError:
                print('Please enter a number')
    return data_list

def get_time():
    time = [(i / 12) * 100 for i in range(1,13)]
    return time

def get_sorted_list(data_list,time,design_dis):
    sorted_flow=[]
    sorted_time=[]
    if design_dis not in data_list:
        sorted_flow= sorted(data_list + [design_dis], reverse=True)
        for i in range(len(sorted_flow)):
            if sorted_flow[i]==design_dis:
                design_time = time[i-1] + (time[i] - time[i-1]) * (sorted_flow[i-1] - design_dis) / (sorted_flow[i-1] - sorted_flow[i+1])
                sorted_time=sorted(time + [design_time])
    else:
        sorted_flow = sorted(data_list, reverse=True)
        sorted_time=time
    return sorted_flow, sorted_time

def get_energy_power(sorted_flow,sorted_time,design_dis,head,eff):
    power=[]
    energy=[]
    for i in range(len(sorted_flow)):
        q = min(sorted_flow[i], design_dis)
        p = 9.81 * q * head * (eff/100) / 1000
        power.append(p)
        if i==0:
            energy.append((sorted_time[i])/100 * (power[i])*365*24 /1000)
        else:
            energy.append((sorted_time[i]-sorted_time[i-1])/100 * (power[i]+power[i-1])/2*365*24 /1000)
    return energy,power

if __name__ == '__main__':
    main()
