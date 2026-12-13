    static void ChapFrames(){
        Open("Harbor");
        Light sun=RenderSettings.sun;
        sun.color=new Color(1,.84f,.65f);sun.intensity=.86f;
        Place("Cab");var eye=new Vector3(0,1.62f,-2.2f);
        Frame("Cab",eye,eye+Quaternion.Euler(6,0,0)*Vector3.forward,57);
        Open("Harbor",60);
        sun=RenderSettings.sun;sun.intensity=.95f;sun.color=new Color(.8f,.86f,1);
        Place("NightMarket",-24,-9,26);Place("TrainRoof",0,0,4);Place("TrainRoof",0,0,21.6f);Place("HarborArch",0,0,25);
        Place("ForkPad",-7.5f,.8f,17);Place("ForkPad",-7.5f,1.5f,24);Place("SouvenirTicket",-7.5f,1.5f,24,180);Place("Coupler",0,0,30.6f);
        Place("Arena",0,0,41.6f);Place("StationLamp",-2.2f,0,1);
        Frame("01_Port",new Vector3(2.37f,3.47f,11.12f),new Vector3(-3.5f,.64f,22.3f),57);
        Frame("Market",new Vector3(-1.6f,1.64f,12.7f),new Vector3(-22,-3,26),49);
        Open("Harbor");Place("StagSignal",16,-.65f,78);Place("BrokenRail",17,-2,71,15);
        Place("ForkPad",10,-.65f,77.5f);Place("CheckpointClock",8.15f,-.65f,77.5f,180);Place("BossArena",4,-.65f,95.5f);
        Frame("02_Stag",new Vector3(8,3.3f,68),new Vector3(13,2.9f,78),57);
        Open("Cloud");Place("FreightRack",-8,-1,9);Place("TrainRoof",0,0,4);Place("Suitcases",-2.2f,0,5,30);Place("Suitcases",2.1f,0,10,-25);Place("Skywalk",0,0,17);Place("SkyIsland",32,-14,26);Place("CloudBank",-30,-12,40);
        Frame("03_Freight",new Vector3(1.24f,2.64f,-2),new Vector3(-2.7f,1.96f,8.4f),57);
        Open("Cloud");Place("WindRail",-6,-.6f,15);Place("WindVane",6,-3,16);Place("SkyIsland",24,-9,46);Place("CloudBank",-25,-12,32);
        for(int i=0;i<3;i++){Place("Skywalk",0,0,1+10*i);if(i>0)Place("Skywalk",10,1.2f,1+10*i);}
        Place("ForkPad",6.5f,.6f,3);Place("ForkPad",7.5f,.6f,29);Place("Arena",0,0,42);Place("SouvenirTicket",10,1.2f,17,180);
        Frame("04_Wind",new Vector3(-1.7f,3.61f,1.77f),new Vector3(2.51f,2.378f,15),57);
        Frame("Island",new Vector3(8,4,28),new Vector3(24,-10,46),57);
        Open("Corona");Place("ReverseDial",-17,0,87,90);Place("RibArch",4,0,73);Place("LightBridge",4,0,63);Place("ForkPad",4,0,71);Place("Arena",4,0,84);Place("ForkPad",4,0,55);
        Frame("05_Time",new Vector3(5.2f,3.41f,56.5f),new Vector3(.5f,1.5f,70.25f),57);
        Frame("Dial",new Vector3(-1.5f,4.84f,79.5f),new Vector3(-17,5.32f,87),49);
        Open("Corona");Place("SolarFurnace",-19,-2,70,80);Place("ForkPad",-11.5f,4.6f,68);Place("SouvenirTicket",-12,4.6f,68,180);Place("ForkPad",-8,4,74);
        Frame("Furnace",new Vector3(3,8,58),new Vector3(-17,7,70),48);
        Open("Sunrise");Place("HeavenGate",0,4,162);Place("Skywalk",0,4,158);Place("ForkPad",0,4,166);Place("FinishBell",0,4,166.5f,180);Place("StationLamp",-2,4,166.5f);Place("StationLamp",2,4,166.5f);
        Frame("06_Gate",new Vector3(1.44f,7.1f,147.2f),new Vector3(0,9.2f,162),57);
        eye=new Vector3(-2,6,158.5f);
        sun=RenderSettings.sun;sun.transform.rotation=Quaternion.Euler(12,158,0);
        Frame("DawnStart",eye,eye+Quaternion.Euler(-2,8,0)*Vector3.forward,54);
        eye=new Vector3(-1,9.4f,163.5f);sun.transform.rotation=Quaternion.Euler(30,158,0);sun.intensity=1.4f;
        Frame("DawnEnd",eye,eye+Quaternion.Euler(-8,0,0)*Vector3.forward,46);
        Open("Cloud");Place("Arena");Place("WindPad",-3,0,0);Place("FinishBell",0,0,0);Place("StationLamp",2,0,0);var on=Place("StationLamp",3,0,0);on.transform.Find("On").gameObject.SetActive(true);on.transform.Find("Off").gameObject.SetActive(false);
        Place("SwitchLever",1.42f,0,-1);Place("SouvenirTicket",-.86f,0,-1.12f);
        Frame("Devices",new Vector3(1.8f,2.4f,-6),new Vector3(0,1.24f,0),44);
    }
