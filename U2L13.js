let wrestlingRing = {
    diameter: 0,
    radius: 0,
    circumference: 0,
    area: 0,
    wrestler1: '',
    wrestler2: '',
  
   
    setDimensions(diameter) {
      this.diameter = diameter;
      this.radius = diameter / 2;
      this.circumference = 2 * Math.PI * this.radius;
      this.area = Math.PI * Math.pow(this.radius, 2);
    },
  

    setWrestlers(name1, name2) {
      this.wrestler1 = name1;
      this.wrestler2 = name2;
    },
  
    
    wrestlingMatch() {
      return `${this.wrestler1} and ${this.wrestler2} are wrestling in a ring with a circumference of ${this.circumference.toFixed(2)} meters and an area of ${this.area.toFixed(2)} square meters.`;
    }
  };
  

  wrestlingRing.setDimensions(9);
  wrestlingRing.setWrestlers("Bob", "Ross");
  
 
  console.log(wrestlingRing.wrestlingMatch());
  
 
  class Circle {
    constructor(diameter) {
      this.diameter = diameter;
      this.radius = diameter / 2;
      this.circumference = 2 * Math.PI * this.radius;
      this.area = Math.PI * Math.pow(this.radius, 2);
    }
  }
  
 
  Circle.prototype.type = "";
  Circle.prototype.stone = "";
  

  let weddingRing = new Circle(20);
  weddingRing.type = "ring";
  weddingRing.stone = "diamond";
  
0
  document.getElementById("output").innerHTML = `
    This circle is a ${weddingRing.type} and has a circumference of ${weddingRing.circumference.toFixed(2)} millimeters and a ${weddingRing.stone} stone.
  `;